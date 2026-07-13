"""Parent shell styles — intentionally empty.

Visual language comes from .streamlit/config.toml + native widgets.
Kept so existing inject_parent_styles() call sites stay stable.
"""

import streamlit as st


def inject_parent_styles():
    return
