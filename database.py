import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Traži DATABASE_URL varijablu okruženja (koju daje Render), a ako je nema, koristi lokalnu SQLite bazu
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./cars.db")

# Prilagodba URL-a za PostgreSQL i psycopg2 upravljački program
if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
  DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql+psycopg2://", 1)
elif DATABASE_URL and DATABASE_URL.startswith("postgresql://"):
  DATABASE_URL = DATABASE_URL.replace(
      "postgresql://", "postgresql+psycopg2://", 1
  )

# SQLite zahtijeva poseban argument, PostgreSQL ne
if DATABASE_URL.startswith("sqlite"):
  engine = create_engine(
      DATABASE_URL, connect_args={"check_same_thread": False}
  )
else:
  engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


# Funkcija za dohvat sesije baze u rutama
def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()