import os
import pandas as pd
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "https://car-market-analyzer-8owp.onrender.com")

st.set_page_config(page_title="Car Market Analyzer", layout="wide")
st.title("🚗 Car Market Analyzer & Smart Deal Finder")

# --- BOČNA TRAKA ZA UPRAVLJANJE BAZOM ---
st.sidebar.header("⚙️ Upravljanje bazom")
if st.sidebar.button("🗑️ Obriši sve oglase iz baze"):
  try:
    res = requests.delete(f"{API_URL}/cars/")
    if res.status_code == 200:
      st.sidebar.success("Baza je uspješno očišćena!")
      st.rerun()
    else:
      st.sidebar.error("Greška pri brisanju baze.")
  except Exception as e:
    st.sidebar.error(f"Nema veze sa serverom: {e}")

# Navigacija pomoću tabova
tab1, tab2 = st.tabs(["📋 Svi oglasi i statistika", "🎯 Smart Deal (Najbolja prilika)"])

with tab1:
  st.header("Pregled i napredno filtriranje tržišta")

  col1, col2, col3 = st.columns(3)
  brand_filter = col1.text_input("Marka (npr. Volkswagen, BMW)")
  model_filter = col2.text_input("Model (npr. Golf, Serija 3)")
  max_price = col3.number_input(
      "Maksimalna cijena (€)", min_value=0, value=0, step=1000
  )

  col4, col5 = st.columns(2)
  fuel_filter = col4.selectbox(
      "Vrsta goriva", ["Svi", "Dizel", "Benzin", "Hibrid", "Električni"]
  )
  max_hp_filter = col5.number_input(
      "Maksimalna snaga (KS)", min_value=0, value=0, step=10
  )

  params = {}
  if brand_filter:
    params["brand"] = brand_filter
  if model_filter:
    params["model"] = model_filter
  if max_price > 0:
    params["max_price"] = max_price
  if fuel_filter != "Svi":
    params["fuel_type"] = fuel_filter
  if max_hp_filter > 0:
    params["max_hp"] = max_hp_filter

  try:
    response = requests.get(f"{API_URL}/cars/", params=params)
    cars_data = response.json() if response.status_code == 200 else []
  except requests.exceptions.ConnectionError:
    st.error("⚠️ Nije moguće spojiti se na FastAPI server!")
    cars_data = []

  if cars_data:
    df = pd.DataFrame(cars_data)

    c1, c2, c3 = st.columns(3)
    c1.metric("Pronađeno oglasa", len(df))
    c2.metric("Prosječna cijena", f"{df['price_eur'].mean():,.2f} €")
    c3.metric("Prosječna kilometraža", f"{df['kilometer'].mean():,.0f} km")

    st.divider()
    st.subheader("📋 Filtrirani popis vozila")

    # Poboljšana tablica s klikabilnim linkovima i formatiranim brojevima
    st.dataframe(
        df[[
            "id",
            "brand",
            "model",
            "year",
            "price_eur",
            "kilometer",
            "fuel_type",
            "hp",
            "location",
            "source_url",
        ]],
        column_config={
            "source_url": st.column_config.LinkColumn(
                "Originalni oglas", display_text="Otvori oglas 🔗"
            ),
            "price_eur": st.column_config.NumberColumn(
                "Cijena", format="%,.0f €"
            ),
            "kilometer": st.column_config.NumberColumn(
                "Kilometraža", format="%,.0f km"
            ),
            "hp": st.column_config.NumberColumn("Snaga", format="%d KS"),
            "year": st.column_config.NumberColumn("Godina", format="%d"),
            "id": st.column_config.NumberColumn("ID", format="%d"),
        },
        use_container_width=True,
    )

    # Dio za brisanje pojedinog oglasa po ID-ju
    st.subheader("🗑️ Ukloni oglas po ID-ju")
    col_id, col_btn = st.columns([2, 1])
    car_id_to_delete = col_id.number_input(
        "Unesi ID oglasa za brisanje", min_value=1, step=1, key="delete_id_input"
    )

    with col_btn:
      st.markdown("<div style='margin-top: 28px;'></div>", unsafe_allow_html=True)
      if st.button("Obriši ovaj oglas", use_container_width=True):
        try:
          del_res = requests.delete(f"{API_URL}/cars/{car_id_to_delete}")
          if del_res.status_code == 200:
            st.success(f"Oglas s ID-jem {car_id_to_delete} je obrisan!")
            st.rerun()
          else:
            st.warning("Oglas s tim ID-jem nije pronađen.")
        except Exception as e:
          st.error(f"Greška: {e}")

    # Vizualizacije (Grafovi)
    st.divider()
    col_g1, col_g2 = st.columns(2)

    with col_g1:
      st.subheader("📊 Prosječna cijena prema godini")
      st.bar_chart(df.groupby("year")["price_eur"].mean())

    with col_g2:
      st.subheader("📉 Odnos cijene i kilometraže")
      st.scatter_chart(df, x="kilometer", y="price_eur", color="fuel_type")

  else:
    st.info("Nema pronađenih automobila za zadane filtere.")

with tab2:
  st.header("🎯 Pronađi najbolji omjer cijene i kvalitete")
  st.write(
      "Unesi željenu marku i model, a naš algoritam će analizirati tržište i"
      " pronaći vozilo koje se financijski najviše isplati!"
  )

  with st.form("smart_deal_form"):
    s_brand = st.text_input("Marka vozila", value="Volkswagen")
    s_model = st.text_input("Model vozila", value="Golf")
    s_max_price = st.number_input(
        "Maksimalni budžet (€)", min_value=0, value=25000, step=1000
    )
    submit_btn = st.form_submit_button("Pronađi najbolju priliku")

    if submit_btn:
      try:
        deal_params = {"brand": s_brand, "model": s_model}
        if s_max_price > 0:
          deal_params["max_price"] = s_max_price

        res = requests.get(f"{API_URL}/cars/best-deal/", params=deal_params)

        if res.status_code == 200:
          car = res.json()
          st.success("🎉 Pronašli smo najbolju ponudu na tržištu!")

          st.markdown(f"### 🏆 {car['brand']} {car['model']} ({car['year']})")
          col_a, col_b, col_c = st.columns(3)
          col_a.metric("Cijena", f"{car['price_eur']:,.2f} €")
          col_b.metric("Kilometraža", f"{car['kilometer']:,} km")
          col_c.metric("Snaga", f"{car['hp']} KS")

          st.write(f"**Gorivo:** {car['fuel_type']} | **Lokacija:** {car['location']}")
          st.markdown(f"[🔗 Otvori originalni oglas]({car['source_url']})")
        else:
          st.warning(
              "Nema pronađenih oglasa koji odgovaraju traženim kriterijima."
          )
      except Exception as e:
        st.error(f"Greška prilikom spajanja na API: {e}")