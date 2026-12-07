from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# Ganti dengan nomor WhatsApp Anda, format internasional tanpa + atau 0 di depan.
# Contoh: 6281234567890
WA_NUMBER = "6289521912438"  # [ISI SENDIRI]

st.set_page_config(
    page_title="Lestari Enviro | Pantau greenhouse dan kandang dari HP",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Sembunyikan elemen bawaan Streamlit agar halaman tampil penuh
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden; height: 0;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {border: none; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "landing.html").read_text(encoding="utf-8")
html = html.replace("{{WA}}", WA_NUMBER)

# Tinggi awal; skrip di dalam halaman menyesuaikannya otomatis
components.html(html, height=5200, scrolling=False)
