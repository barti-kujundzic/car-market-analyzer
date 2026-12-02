from database import SessionLocal, engine
import models
import schemas
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

# Kreiramo tablice u bazi ako ne postoje
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Car Market Analyzer API",
    description="API za analizu rabljenih automobila i pronalaženje najboljih prilika.",
    version="1.0.0",
)

# Omogućujemo CORS da frontend može komunicirati s backendom
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Ovisnost (Dependency) za dohvat baze podataka
def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()


@app.get("/")
def read_root():
  return {"message": "Dobrodošli u Car Market Analyzer API!"}


# Dohvat automobila s naprednim filtriranjem
@app.get("/cars/", response_model=list[schemas.CarResponse])
def get_cars(
    brand: str | None = None,
    model: str | None = None,
    max_price: float | None = None,
    fuel_type: str | None = None,
    max_hp: int | None = None,
    db: Session = Depends(get_db),
):
  query = db.query(models.Car)

  if brand:
    query = query.filter(models.Car.brand.ilike(f"%{brand}%"))
  if model:
    query = query.filter(models.Car.model.ilike(f"%{model}%"))
  if max_price:
    query = query.filter(models.Car.price_eur <= max_price)
  if fuel_type and fuel_type != "Svi":
    query = query.filter(models.Car.fuel_type.ilike(f"%{fuel_type}%"))
  if max_hp:
    query = query.filter(models.Car.hp <= max_hp)

  return query.all()

# Dodavanje novog automobila uz zaštitu od duplikata prema source_url-u
@app.post("/cars/", response_model=schemas.CarResponse, status_code=201)
def create_car(car: schemas.CarCreate, db: Session = Depends(get_db)):
  # Provjeri postoji li oglas s istim linkom u bazi
  existing_car = (
      db.query(models.Car)
      .filter(models.Car.source_url == car.source_url)
      .first()
  )

  if existing_car:
    # Ako oglas već postoji, ažuriramo cijenu i kilometre (u slučaju da su se promijenili na Njuškalu)
    existing_car.price_eur = car.price_eur
    existing_car.kilometer = car.kilometer
    db.commit()
    db.refresh(existing_car)
    return existing_car

  # Ako oglas ne postoji, stvaramo novi zapis
  db_car = models.Car(**car.dict())
  db.add(db_car)
  db.commit()
  db.refresh(db_car)
  return db_car


# Ruta za pronalaženje najbolje prilike (Smart Deal)
@app.get("/cars/best-deal/", response_model=schemas.CarResponse)
def get_best_deal(
    brand: str,
    model: str,
    max_price: float | None = None,
    db: Session = Depends(get_db),
):
  query = db.query(models.Car).filter(
      models.Car.brand.ilike(brand), models.Car.model.ilike(model)
  )

  if max_price:
    query = query.filter(models.Car.price_eur <= max_price)

  cars = query.all()

  if not cars:
    raise HTTPException(
        status_code=404, detail="Nema automobila koji zadovoljavaju zadane kriterije."
    )

  # Izračun prosječne cijene za taj model
  avg_price = sum(c.price_eur for c in cars) / len(cars)

  # Smart Deal Algoritam bodovanja:
  best_car = None
  best_score = -float("inf")

  for car in cars:
    price_diff_ratio = (
        avg_price - car.price_eur
    ) / avg_price  # Pozitivno ako je jeftiniji od prosjeka
    km_penalty = car.kilometer / 100000.0  # Manje kilometara = bolji score

    score = (price_diff_ratio * 100) - (km_penalty * 3)

    if score > best_score:
      best_score = score
      best_car = car

  return best_car


# VAŽNO: Brisanje svih automobila mora biti PRIJE rute s dinamičkim {car_id}-om
@app.delete("/cars/")
def delete_all_cars(db: Session = Depends(get_db)):
  db.query(models.Car).delete()
  db.commit()
  return {"message": "Svi oglasi su uspješno obrisani iz baze."}


# Brisanje pojedinačnog automobila prema ID-u
@app.delete("/cars/{car_id}")
def delete_car(car_id: int, db: Session = Depends(get_db)):
  car = db.query(models.Car).filter(models.Car.id == car_id).first()
  if not car:
    raise HTTPException(status_code=404, detail="Automobil nije pronađen.")
  
  db.delete(car)
  db.commit()
  return {"message": f"Automobil s ID-jem {car_id} je uspješno obrisan."}