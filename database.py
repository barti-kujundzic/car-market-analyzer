from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Definiramo putanju do SQLite baze podataka (stvorit će se datoteka cars.db)
SQLALCHEMY_DATABASE_URL = "sqlite:///./cars.db"

# Stvaranje engine-a za komunikaciju s bazom
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Stvaranje lokalne sesije
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Bazna klasa za naše modele (tablice)
Base = declarative_base()


# Funkcija koja će nam kasnije trebati za dohvat sesije baze u rutama
def get_db():
  db = SessionLocal()
  try:
    yield db
  finally:
    db.close()