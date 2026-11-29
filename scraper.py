import re
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import requests

API_URL = "https://car-market-analyzer-8owp.onrender.com/cars/"

VALID_FUELS = ["dizel", "benzin", "hibrid", "električni", "plin", "lpg"]


def parse_title(title_text):
  parts = title_text.strip().split()
  if not parts:
    return "Nepoznato", "Nepoznato"

  brand = parts[0]
  if brand.lower() == "bmw" and len(parts) > 2:
    model = f"{parts[1]} {parts[2]}"
  elif len(parts) > 1:
    model = parts[1]
  else:
    model = "Nepoznato"

  return brand, model


def parse_specifications(soup):
  specs = {
      "year": None,
      "kilometer": None,
      "fuel_type": "Nepoznato",
      "hp": 0,
      "location": "Hrvatska",
  }

  text_content = soup.get_text(separator="\n")
  lines = [line.strip() for line in text_content.split("\n") if line.strip()]

  for i, line in enumerate(lines):
    if i + 1 >= len(lines):
      break
    next_val = lines[i + 1]

    if "Godina proizvodnje" in line:
      match = re.search(r"\d{4}", next_val)
      if match:
        specs["year"] = int(match.group())

    elif "Prijeđeni kilometri" in line:
      clean_km = re.sub(r"[^\d]", "", next_val)
      if clean_km:
        specs["kilometer"] = int(clean_km)

    elif "Motor" in line or "Vrsta motora" in line:
      val_lower = next_val.lower()
      if any(fuel in val_lower for fuel in VALID_FUELS):
        specs["fuel_type"] = next_val

    elif "Snaga motora" in line:
      match = re.search(r"\d+", next_val)
      if match:
        specs["hp"] = int(match.group())

    elif "Lokacija vozila" in line:
      specs["location"] = next_val

  return specs


def scrape_njuskalo():
  with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Prolazimo kroz prve 3 stranice pretrage
    total_pages = 3

    for page_num in range(1, total_pages + 1):
      search_url = f"https://www.njuskalo.hr/auti?page={page_num}"
      print(f"\n📂 Otvaram stranicu {page_num}: {search_url}")

      try:
        page.goto(search_url)
        page.wait_for_timeout(3000)

        # Prihvaćamo kolačiće samo na prvoj stranici ako se pojave
        if page_num == 1:
          try:
            page.click("button:has-text('Prihvaćam')", timeout=2000)
          except:
            pass

        all_links = page.locator("a").evaluate_all(
            "elements => elements.map(e => e.href)"
        )
        car_links = list(
            set([link for link in all_links if "/auti/" in link and len(link) > 30])
        )

        print(
            f"Pronađeno {len(car_links)} linkova automobila na stranici"
            f" {page_num}."
        )

        for link in car_links:
          print(f"Učitavam oglas: {link}")
          try:
            page.goto(link)
            page.wait_for_timeout(2000)

            soup = BeautifulSoup(page.content(), "html.parser")

            price_elem = soup.find(
                "dd", class_="ClassifiedDetailSummary-priceDomestic"
            )
            if not price_elem:
              continue

            clean_price = re.sub(r"[^\d]", "", price_elem.text)
            price_eur = float(clean_price) if clean_price else 0.0

            title_elem = soup.find("h1")
            title_text = title_elem.text.strip() if title_elem else ""
            if not title_text:
              continue

            brand, model = parse_title(title_text)
            specs = parse_specifications(soup)

            if (
                not specs["year"]
                or not specs["kilometer"]
                or specs["fuel_type"] == "Nepoznato"
                or price_eur <= 500
            ):
              continue

            car_data = {
                "brand": brand,
                "model": model,
                "year": specs["year"],
                "price_eur": price_eur,
                "kilometer": specs["kilometer"],
                "fuel_type": specs["fuel_type"],
                "hp": specs["hp"],
                "location": specs["location"],
                "source_url": link,
            }

            response = requests.post(API_URL, json=car_data)
            if response.status_code == 200:
              print(
                  f"✅ Spremljeno: {brand} {model} ({specs['year']}) -"
                  f" {specs['kilometer']} km - {price_eur} €"
              )

          except Exception as e:
            print(f"Greška kod obrade pojedinačnog oglasa: {e}")

      except Exception as e:
        print(f"Greška kod otvaranja stranice {page_num}: {e}")

    browser.close()
    print("\n🎉 Scraping s više stranica uspješno završen!")


if __name__ == "__main__":
  scrape_njuskalo()