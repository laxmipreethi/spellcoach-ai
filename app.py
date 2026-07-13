import streamlit as st

from UI.auth_view import (
    render_parent_login,
    render_welcome,
    reset_session_on_exit,
)
from UI.child_styles import inject_child_styles
from UI.components import render_child_header, render_empty_state
from UI.learning_mode import render_learning_mode
from UI.parent_dashboard import render_parent_dashboard
from UI.parent_styles import inject_parent_styles
from UI.practice_mode import render_practice_mode
from UI.theme import inject_base_styles
from services.demo_seed import is_demo_mode, reset_demo_data, seed_demo_data
from services.storage_service import list_weekly_lists


st.set_page_config(
    page_title="SpellCoach AI",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="collapsed",
)

inject_base_styles()

if "app_view" not in st.session_state:
    st.session_state.app_view = "welcome"

if is_demo_mode() and not list_weekly_lists():
    seed_demo_data()


def render_demo_controls():
    if not is_demo_mode():
        return

    with st.sidebar:
        st.caption("Live demo")
        if st.button("Reset demo data", use_container_width=True):
            reset_demo_data()
            reset_session_on_exit()
            st.session_state.app_view = "welcome"
            st.rerun()


def render_child_shell():
    inject_child_styles()
    render_demo_controls()

    weekly_lists = []

    with st.sidebar:
        st.subheader("SpellCoach")
        st.caption("Choose your list and mode")

        if st.button(
            "Back",
            use_container_width=True,
        ):
            reset_session_on_exit()
            st.session_state.app_view = "welcome"
            st.rerun()

        weekly_lists = list_weekly_lists()

        if weekly_lists:
            list_labels = [
                (
                    f"{weekly_list.term_details} · "
                    f"{weekly_list.week_details}"
                )
                for weekly_list in weekly_lists
            ]

            selected_list_label = st.selectbox(
                "Spelling list",
                list_labels,
            )

    with st.container(key="child_shell"):
        if not weekly_lists:
            render_child_header()
            render_empty_state(
                "📚",
                "Nothing to practise yet",
                "Ask a grown-up to upload this week's spelling list.",
            )
            st.stop()

        selected_list_index = list_labels.index(selected_list_label)
        selected_weekly_list = weekly_lists[selected_list_index]

        selected_term_name = selected_weekly_list.term_details
        selected_week_name = selected_weekly_list.week_details
        words = selected_weekly_list.words

        render_child_header(selected_term_name, selected_week_name)

        if not words:
            st.warning("This weekly list contains no words.")
            st.stop()

        selected_list_key = f"{selected_term_name}-{selected_week_name}"

        if st.session_state.get("selected_list") != selected_list_key:
            st.session_state.selected_list = selected_list_key
            st.session_state.practice_index = 0
            st.session_state.score = 0
            st.session_state.answered_correctly = False
            st.session_state.practice_complete = False

        mode = st.radio(
            "Mode",
            ["Learning Mode", "Practice Mode"],
            horizontal=True,
            label_visibility="collapsed",
        )

        if mode == "Learning Mode":
            render_learning_mode(
                selected_term_name,
                selected_week_name,
                words,
            )
        else:
            render_practice_mode(
                selected_term_name,
                selected_week_name,
                selected_list_key,
                words,
            )


def render_parent_shell():
    inject_parent_styles()
    render_demo_controls()

    with st.sidebar:
        st.subheader("SpellCoach")
        st.caption("Parent area")

        if st.session_state.get("parent_email"):
            st.caption(st.session_state.parent_email)

        if st.button("Log out", use_container_width=True):
            reset_session_on_exit()
            st.session_state.app_view = "welcome"
            st.rerun()

    with st.container(key="parent_shell"):
        render_parent_dashboard()


app_view = st.session_state.app_view

if app_view == "welcome":
    render_welcome()
    st.stop()

if app_view == "parent_login":
    render_parent_login()
    st.stop()

if app_view == "parent_app":
    if not st.session_state.get("parent_authenticated"):
        st.session_state.app_view = "parent_login"
        st.rerun()

    render_parent_shell()
    st.stop()

if app_view == "child_app":
    render_child_shell()
    st.stop()

st.session_state.app_view = "welcome"
st.rerun()
