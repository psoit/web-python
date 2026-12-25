import streamlit as st
import pandas as pd
import numpy as np

# Nastavení vzhledu stránky
st.set_page_config(page_title="Python Demo App", layout="wide")

st.title("🚀 Moje Python aplikace běží na Renderu!")
st.write("Tato stránka je generovaná čistě z Pythonu přes GitHub a Render.com.")

# Boční panel s ovládáním
st.sidebar.header("Ovládací panel")
pocet_dnu = st.sidebar.slider("Počet dnů v grafu", min_value=5, max_value=60, value=20)
zobrazit_tabulku = st.sidebar.checkbox("Zobrazit tabulku s daty", value=True)

# Vygenerování ukázkových dat
data = pd.DataFrame({
    "Den": range(1, pocet_dnu + 1),
    "Tržby (Kč)": np.random.randint(1000, 5000, size=pocet_dnu),
    "Návštěvnost": np.random.randint(50, 400, size=pocet_dnu)
})

# Rozdělení obrazovky na dva sloupce
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Interaktivní graf")
    st.line_chart(data.set_index("Den"))

with col2:
    st.subheader("🧩 Testování vlastního HTML")
    html_vstup = st.text_area(
        "Upravte HTML kód a sledujte změnu v reálném čase:",
        value="""<section style="background-color: #f0f2f6; padding: 15px; border-radius: 8px; color: #31333F;">
  <h3 style="margin-top: 0;">Testovací nadpis sekce</h3>
  <p>Ukázkový odstavec s <strong>tučným textem</strong> a <em>kurzívou</em>.</p>
  <ul style="list-style-type: disc; padding-left: 20px;">
    <li>První položka odrážkového seznamu</li>
    <li>Druhá položka s <code>inline kódem</code></li>
    <li>Třetí položka seznamu</li>
  </ul>
</section>""",
        height=220
    )
    st.markdown(html_vstup, unsafe_allow_html=True)

# Podmíněné zobrazení tabulky
if zobrazit_tabulku:
    st.subheader("📊 Surová data")
    st.dataframe(data, use_container_width=True)
