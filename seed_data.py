import random
from database import SessionLocal, engine
import models

# Osiguravamo da tablica postoji
models.Base.metadata.create_all(bind=engine)

# Popis marki, modela, gradova i goriva
brands_models = {
    "Volkswagen": ["Golf", "Passat", "Polo"],
    "Audi": ["A4", "A6", "Q3"],
    "BMW": ["Serija 3", "Serija 5", "X1"],
    "Skoda": ["Octavia", "Fabia", "Superb"],
    "Renault": ["Clio", "Megane", "Captur"],
}

locations = ["Split", "Zagreb", "Rijeka", "Zadar", "Šibenik", "Dubrovnik"]
fuel_types = ["Benzin", "Dizel", "Hibrid"]


def seed_database(n=15):
  db = SessionLocal()

  print(f"Generiram {n} lažnih oglasa automobila...")

  for _ in range(n):
    brand = random.choice(list(brands_models.keys()))
    model = random.choice(brands_models[brand])
    year = random.randint(2012, 2023)
    kilometer = random.randint(40000, 220000)

    # Računamo cijenu otprilike prema godini i kilometraži
    base_price = 8000 + (year - 2010) * 1200 - (kilometer // 1000) * 20
    price_eur = max(
        float(random.randint(int(base_price * 0.8), int(base_price * 1.2))), 4500
    )

    hp = random.choice([90, 110, 140, 150, 190, 204])
    fuel_type = random.choice(fuel_types)
    location = random.choice(locations)

    car = models.Car(
        brand=brand,
        model=model,
        year=year,
        price_eur=round(price_eur, 2),
        kilometer=kilometer,
        fuel_type=fuel_type,
        hp=hp,
        location=location,
        source_url=f"https://www.njuskalo.hr/{brand.lower()}-{model.lower()}-oglas",
    )

    # OVO JE KLJUČNO - dodajemo auto u sesiju baze!
    db.add(car)

  db.commit()
  db.close()
  print("Uspješno uneseni lažni podaci u bazu!")


if __name__ == "__main__":
  seed_database()