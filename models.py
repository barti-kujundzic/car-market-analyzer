from database import Base
from sqlalchemy import Column, Float, Integer, String


class Car(Base):
  __tablename__ = "cars"

  id = Column(Integer, primary_key=True, index=True)
  brand = Column(String, index=True)  # Marka automobila (npr. Volkswagen)
  model = Column(String, index=True)  # Model (npr. Golf)
  year = Column(Integer)  # Godina proizvodnje
  price_eur = Column(Float)  # Cijena u eurima
  kilometer = Column(Integer)  # Kilometraža
  fuel_type = Column(String)  # Vrsta goriva (Benzin, Dizel...)
  hp = Column(Integer)  # Konjske snage
  location = Column(String)  # Lokacija / Grad
  source_url = Column(String, unique=True, nullable=True)  # Link na oglas