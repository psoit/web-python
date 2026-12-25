import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Moje App na Renderu", layout="wide")
st.title("🚀 Běžíme na Render.com!")

pocet = st.slider("Vyber počet dnů", 5, 50, 20)
data = pd.DataFrame({
    "Tržby": np.random.randint(100, 1000, size=pocet),
    "Návštěvnost": np.random.randint(50, 500, size=pocet)
})

st.line_chart(data)

html_kod = st.text_area(
    "Otestujte si HTML odrážky živě:",
    '<ul style="list-style-type: disc; padding-left: 20px;"><li>První bod</li><li>Druhý bod</li></ul>'
)
st.markdown(html_kod, unsafe_allow_html=True)

