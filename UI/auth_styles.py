"""Auth chrome only — hide sidebar on Entry and Sign In.

No layout CSS. Product look comes from theme + native Streamlit widgets.
"""

import streamlit as st

# Narrow chrome rule: Streamlit test IDs only. No generic tag selectors.
_AUTH_CHROME = """
<style>
    [data-testid="stSidebar"],
    [data-testid="collapsedControl"] {
        display: none !important;
    }
</style>
"""


def inject_auth_styles():
    st.markdown(_AUTH_CHROME, unsafe_allow_html=True)
