"""SpellCoach AI shared presentation chrome — design system v1."""

import streamlit as st

PRIMARY = "#4A90E2"

# Minimal shared polish only: hide Streamlit chrome, readable type, button height.
# No layout theatre. Product colour comes from config.toml.
BASE_CSS = f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');

    html, body, .stApp {{
        font-family: "Nunito", "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    }}

    #MainMenu {{ visibility: hidden; }}
    footer {{ visibility: hidden; }}
    header[data-testid="stHeader"] {{
        background: transparent;
    }}

    div[data-testid="stAppViewContainer"] .main .block-container {{
        padding-top: 1.5rem;
        max-width: 880px;
    }}

    .stApp div[data-testid="stButton"] > button {{
        min-height: 48px;
        border-radius: 12px;
        font-weight: 600;
        font-family: "Nunito", sans-serif;
    }}

    .stApp div[data-testid="stButton"] > button[kind="primary"] {{
        color: #FFFFFF !important;
        background-color: {PRIMARY} !important;
        border: 1px solid {PRIMARY} !important;
    }}

    .stApp div[data-testid="stButton"] > button[kind="primary"] p,
    .stApp div[data-testid="stButton"] > button[kind="primary"] div {{
        color: #FFFFFF !important;
    }}

    .stApp label[data-testid="stWidgetLabel"],
    .stApp label[data-testid="stWidgetLabel"] span {{
        color: #1F2D3D !important;
        font-weight: 600;
    }}

    .stApp div[data-testid="stCaptionContainer"] p {{
        color: #5B6777 !important;
    }}

    .stApp .main h1, .stApp .main h2, .stApp .main h3 {{
        color: #1F2D3D;
        font-family: "Nunito", sans-serif;
    }}
</style>
"""


def inject_base_styles():
    st.markdown(BASE_CSS, unsafe_allow_html=True)
