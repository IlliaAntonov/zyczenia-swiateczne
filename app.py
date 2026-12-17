import streamlit as st
import random

st.set_page_config(page_title="Życzenia świąteczne", page_icon="🎄")

st.title("🎄 Generator życzeń świątecznych 🎄")

imie = st.text_input("Dla kogo są życzenia?", "Przyjaciel")

zyczenia = [
    "zdrowych, spokojnych i radosnych Świąt Bożego Narodzenia!",
    "Świąt pełnych ciepła, uśmiechu i rodzinnej atmosfery!",
    "wielu prezentów pod choinką i szczęśliwego Nowego Roku!",
    "magicznych Świąt i samych sukcesów w 2027 roku!",
]

if st.button("Wygeneruj życzenia"):
    tekst = random.choice(zyczenia)
    st.success(f"Drogi/a {imie}, życzę Ci {tekst}")
    st.snow()  # animacja śniegu

st.write("---")
st.caption("Projekt testowy - deploy na Render")