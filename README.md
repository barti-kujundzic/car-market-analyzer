# 🚗 Car Market Analyzer & Smart Deal Finder

Full-stack web aplikacija za prikupljanje, analizu i pronalaženje najisplativijih prilika na tržištu rabljenih automobila u Hrvatskoj.

Sustav automatski prikuplja stvarne podatke s domaćih oglasnika, čisti ih i pohranjuje u relacijsku bazu podataka, te pomoću heurističkog algoritma bodovanja izdvaja vozila s najboljim omjerom cijene, starosti i prijeđenih kilometara.

---

## ✨ Ključne funkcionalnosti

- **Automatizirani Web Scraping:** Prikupljanje podataka s oglasnika (Njuškalo) pomoću `Playwright` i `BeautifulSoup` biblioteka, uključujući automatsku paginaciju i čišćenje nestrukturiranog teksta pomoću regularnih izraza (`Regex`).
- **RESTful API Backend:** Brz i skalabilan backend izrađen u `FastAPI` okviru s podrškom za napredno filtriranje (marka, model, cijena, gorivo, snaga motora) i CRUD operacije nad bazom.
- **Smart Deal Algoritam:** Analiza tržišnog prosjeka za traženi model i izračun indeksa isplativosti (_Deal Score_) koji nagrađuje vozila ispod prosječne tržišne cijene s manjom kilometražom.
- **Interaktivna Analitika:** Pregledno `Streamlit` korisničko sučelje s vizualizacijama prosječnih cijena po godištima, statističkim metrikama i upravljanjem bazom podataka.

---

## 🛠️ Tehnološki stog (Tech Stack)

- **Backend:** Python, FastAPI, Uvicorn, SQLAlchemy, Pydantic
- **Baza podataka:** SQLite
- **Data Scraping & Obrada:** Playwright, BeautifulSoup4, Pandas, Regex
- **Frontend & Vizualizacija:** Streamlit

---

## 🏗️ Arhitektura projekta

```text
car-market-analyzer/
├── database.py       # Konfiguracija SQLite baze i SQLAlchemy sesije
├── models.py         # ORM modeli tablica u bazi podataka
├── schemas.py        # Pydantic sheme za validaciju API zahtjeva i odgovora
├── main.py           # FastAPI aplikacija, REST rute i Smart Deal algoritam
├── scraper.py        # Playwright + BS4 skripta za prikupljanje i čišćenje oglasa
├── frontend.py       # Streamlit korisničko sučelje i grafički prikazi
├── requirements.txt  # Popis potrebnih Python paketa
└── README.md         # Dokumentacija projekta
```
