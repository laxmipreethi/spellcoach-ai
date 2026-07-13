"""Child shell styles — intentionally empty.

Visual language comes from .streamlit/config.toml + native widgets.
Kept so existing inject_child_styles() call sites stay stable.
"""

import streamlit as st


def inject_child_styles():
    return
