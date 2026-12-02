# 🚗 Car Market Analyzer & Smart Deal Finder

A full-stack data-driven application developed to analyze the **used car market in Croatia** and identify the most valuable vehicle listings.

The application automatically collects real-world vehicle listings from Croatian automotive marketplaces, processes and stores the data in a cloud-hosted PostgreSQL database, and uses a heuristic scoring algorithm to identify vehicles with the best price-to-value ratio.

The system includes an automated web scraping pipeline, a RESTful API, an interactive analytics dashboard and a Smart Deal Finder designed to help users make more informed decisions when buying a used car.

🔗 **Live Application (Frontend):** [Car Market Analyzer Streamlit App](https://car-market-analyzer.streamlit.app/)

⚙️ **Live API Documentation (Swagger):** [Car Market Analyzer API Docs](https://car-market-analyzer-8owp.onrender.com/docs)

---

## ✨ Features

- 🔎 **Automated Web Scraping:** Collects used car listings from Njuškalo using Playwright and BeautifulSoup, including automatic pagination and vehicle specification extraction.
- 🧹 **Data Cleaning & Normalization:** Processes unstructured listing data using Python, Pandas and Regular Expressions.
- 🛡️ **Duplicate Prevention & Smart Updates:** Uses the unique `source_url` of each listing to prevent duplicate records. Existing listings are updated with the latest price and mileage instead of being inserted again.
- 🔌 **RESTful API:** FastAPI backend providing vehicle listing endpoints, CRUD operations and advanced filtering.
- 🔍 **Advanced Vehicle Filtering:** Filter listings by brand, model, maximum price, fuel type and engine power.
- 💰 **Smart Deal Finder:** A heuristic scoring algorithm that compares vehicle prices against the market average and evaluates age and mileage to identify potentially undervalued listings.
- 📊 **Interactive Market Analytics:** Streamlit dashboard featuring formatted vehicle tables, average price charts by model year and price-versus-mileage scatter plots.
- 🔗 **Direct Listing Links:** Clickable links that allow users to open original vehicle advertisements directly from the dashboard.
- ☁️ **Cloud Deployment:** Publicly accessible frontend, backend API and cloud database.

## 🛠️ Technologies

### Backend

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic

### Database

- PostgreSQL – production database hosted on Render
- SQLite – local development database

### Data Scraping & Processing

- Playwright
- BeautifulSoup4
- Pandas
- Regular Expressions (Regex)

### Frontend & Visualization

- Streamlit
- Interactive data tables and charts

### Cloud & Deployment

- Render – backend API and PostgreSQL database
- Streamlit Community Cloud – frontend deployment
- Git
- GitHub

## 🏗️ Architecture

The application follows a modular architecture that separates data collection, database management, API functionality and data visualization.

```text
car-market-analyzer/
├── database.py       # PostgreSQL/SQLite connection and SQLAlchemy sessions
├── models.py         # SQLAlchemy ORM database models
├── schemas.py        # Pydantic request and response validation schemas
├── main.py           # FastAPI routes, duplicate prevention and Smart Deal algorithm
├── scraper.py        # Playwright + BeautifulSoup scraper and API integration
├── frontend.py       # Streamlit dashboard, tables and interactive charts
├── requirements.txt   # Python dependencies
└── README.md         # Project documentation
```

### Data Pipeline

The application transforms raw vehicle advertisements into structured data through an automated data pipeline.

```text
Njuškalo Listings
       │
       ▼
Automated Web Scraping
(Playwright + BeautifulSoup)
       │
       ▼
Data Extraction & Cleaning
(Pandas + Regex)
       │
       ▼
FastAPI REST API
       │
       ▼
Duplicate Detection
(source_url)
       │
       ▼
PostgreSQL Database
(Render Cloud)
       │
       ▼
Streamlit Dashboard
       │
       ▼
Market Analytics & Smart Deals
```

## 💰 Smart Deal Algorithm

The Smart Deal Finder evaluates vehicle listings by comparing their price, age and mileage against similar vehicles available on the market.

The algorithm calculates a **Deal Score** that helps identify potentially attractive purchase opportunities.

The scoring logic considers:

- Vehicle price compared to the market average
- Vehicle age and model year
- Mileage relative to comparable listings
- Overall price-to-value ratio

Vehicles priced below the market average, particularly those with lower mileage, receive a more favorable score.

The algorithm provides a data-driven approach to comparing listings and discovering potentially undervalued vehicles.

## 🛡️ Data Integrity & Duplicate Prevention

To maintain a consistent and reliable dataset, the backend implements duplicate prevention based on the unique URL of each vehicle listing.

When a new listing is submitted:

1. The backend checks whether the `source_url` already exists in the database.
2. If the listing is new, a new database record is created.
3. If the listing already exists, its price and mileage are updated.
4. Duplicate records are avoided while keeping the stored data up to date.

This approach allows the scraper to run repeatedly without unnecessarily duplicating vehicle listings.

## 📊 Interactive Dashboard

The Streamlit frontend provides an interactive overview of the Croatian used car market.

The dashboard includes:

- Vehicle listing tables with formatted data
- Direct links to original advertisements
- Average vehicle prices by model year
- Price distribution and market statistics
- Price-versus-mileage scatter plots
- Smart Deal rankings
- Vehicle filtering and exploration

The visualizations help users understand market trends and compare vehicles based on their price and specifications.

## ☁️ Deployment

The application is deployed using cloud services to provide public access to the frontend, backend API and database.

| Component           | Platform                  |
| ------------------- | ------------------------- |
| Frontend            | Streamlit Community Cloud |
| Backend API         | Render                    |
| Production Database | PostgreSQL on Render      |
| Local Database      | SQLite                    |

The backend connects to the production PostgreSQL database through its configured database connection string, while SQLite can be used for local development.

### Live Links

- **Frontend:** [car-market-analyzer.streamlit.app](https://car-market-analyzer.streamlit.app/)
- **Backend API:** [car-market-analyzer-8owp.onrender.com](https://car-market-analyzer-8owp.onrender.com/)
- **Swagger Documentation:** [API Docs](https://car-market-analyzer-8owp.onrender.com/docs)

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/barti-kujundzic/car-market-analyzer.git
cd car-market-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

For local development, the application can use SQLite.

For production, configure the PostgreSQL connection using the appropriate database connection string.

Make sure the required environment variables are configured according to the implementation in `database.py`.

### 5. Run the backend

Start the FastAPI development server:

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### 6. Run the frontend

In a separate terminal, start the Streamlit dashboard:

```bash
streamlit run frontend.py
```

The frontend will be available at:

```text
http://localhost:8501
```

### 7. Run the scraper

To collect vehicle listings and submit them to the backend:

```bash
python scraper.py
```

The scraper extracts vehicle information, cleans the collected data and sends the listings to the API.

The backend handles database insertion, duplicate detection and updates to existing listings.

## 📸 Screenshots

Screenshots can be added to the repository to showcase the application's main features.

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Vehicle Listings

![Vehicle Listings](screenshots/vehicle-listings.png)

### Market Analytics

![Market Analytics](screenshots/market-analytics.png)

### Smart Deal Finder

![Smart Deal Finder](screenshots/smart-deals.png)

## 👨‍💻 My Role

I designed and developed the application, including the automated data collection pipeline, backend API, database integration, Smart Deal algorithm and interactive dashboard.

My work included:

- Building an automated web scraper using Playwright and BeautifulSoup
- Implementing pagination and extracting vehicle specifications
- Cleaning and normalizing unstructured data using Regex and Pandas
- Designing database models with SQLAlchemy
- Integrating PostgreSQL for cloud-based data storage
- Supporting SQLite for local development
- Implementing duplicate detection using `source_url`
- Developing RESTful API endpoints with FastAPI
- Implementing advanced filtering and CRUD operations
- Developing the Smart Deal scoring algorithm
- Building interactive analytics and visualizations with Streamlit
- Deploying the backend and database to Render
- Deploying the frontend to Streamlit Community Cloud

## 📚 What I Learned

This project provided practical experience developing and deploying a **full-stack data analysis application** using real-world data.

I gained experience with:

- Automated web scraping and browser automation
- Extracting and processing unstructured data
- Data cleaning and normalization
- REST API development with FastAPI
- Relational database design and ORM
- PostgreSQL and SQLite integration
- Database operations and duplicate prevention
- Data analysis with Pandas
- Heuristic scoring algorithms
- Interactive data visualization
- Cloud deployment and production configuration
- Building modular and maintainable Python applications

## 🎯 Project Goal

The goal of Car Market Analyzer & Smart Deal Finder is to make the Croatian used car market easier to understand by transforming publicly available vehicle listings into structured data and actionable insights.

By combining automated data collection, cloud database storage, market analytics and a Smart Deal scoring algorithm, the application helps users discover potentially better deals and make more informed used car purchasing decisions.

---

**Car Market Analyzer & Smart Deal Finder**  
_A data-driven approach to finding better deals in the Croatian used car market._
