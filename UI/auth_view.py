"""Entry and Parent Sign In — design system v1 (native Streamlit)."""

from pathlib import Path

import streamlit as st

from UI.auth_styles import inject_auth_styles
from services.demo_seed import is_demo_mode

MASCOT_IMAGE = Path(__file__).resolve().parent.parent / "assets" / "mascot.svg"

TAGLINE = "Helping children become confident spellers, one word at a time."


def reset_session_on_exit():
    keys_to_clear = [
        "selected_list",
        "practice_index",
        "score",
        "answered_correctly",
        "practice_complete",
        "user_role",
        "parent_authenticated",
        "parent_email",
        "pdf_draft",
        "pdf_upload_name",
        "show_pdf_upload",
    ]

    for key in keys_to_clear:
        if key in st.session_state:
            del st.session_state[key]


def validate_demo_login(email, password):
    try:
        demo_email = st.secrets["DEMO_PARENT_EMAIL"]
        demo_password = st.secrets["DEMO_PARENT_PASSWORD"]
    except (KeyError, FileNotFoundError):
        return False, (
            "Parent login is not configured. "
            "Please add demo credentials to .streamlit/secrets.toml."
        )

    if (
        email.strip().lower() != str(demo_email).strip().lower()
        or password != demo_password
    ):
        return False, "That email or password didn't work. Please try again."

    return True, None


def _brand_mark(width: int) -> None:
    left, centre, right = st.columns([2, 1, 2])
    with centre:
        st.image(str(MASCOT_IMAGE), width=width)


def _path_panel(
    *,
    eyebrow: str,
    title: str,
    description: str,
    cta: str,
    key: str,
    destination: str,
    set_child_role: bool = False,
) -> None:
    """One decision panel. White bordered surface + filled primary CTA."""
    with st.container(border=True):
        st.caption(eyebrow)
        st.subheader(title)
        st.write(description)
        if st.button(
            cta,
            key=key,
            type="primary",
            use_container_width=True,
        ):
            st.session_state.app_view = destination
            if set_child_role:
                st.session_state.user_role = "child"
            st.rerun()


def render_welcome():
    """EntryPage — brand, promise, path chooser."""
    inject_auth_styles()

    _brand_mark(120)

    title_left, title_centre, title_right = st.columns([1, 3, 1])
    with title_centre:
        st.title("SpellCoach AI")
        st.write(TAGLINE)

    parent_col, child_col = st.columns(2, gap="large")

    with parent_col:
        _path_panel(
            eyebrow="PARENT PATH",
            title="For parents",
            description="Upload weekly lists and see where practice will help.",
            cta="Continue →",
            key="welcome_parent_login",
            destination="parent_login",
        )

    with child_col:
        _path_panel(
            eyebrow="CHILD PATH",
            title="For children",
            description="Learn and practise this week's words with kind feedback.",
            cta="Start →",
            key="welcome_child",
            destination="child_app",
            set_child_role=True,
        )

    if is_demo_mode():
        st.caption("Live demo")


def render_parent_login():
    """SignInPage — calm authentication."""
    inject_auth_styles()

    _brand_mark(72)

    heading_left, heading_centre, heading_right = st.columns([1, 2, 1])
    with heading_centre:
        st.subheader("Welcome back")
        st.caption("Sign in to manage lists and progress.")

        with st.form("parent_login_form", clear_on_submit=False, border=True):
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input(
                "Password",
                placeholder="Enter your password",
                type="password",
            )
            submitted = st.form_submit_button(
                "Sign in",
                type="primary",
                use_container_width=True,
            )

        if submitted:
            if not email.strip():
                st.warning("Pop in your email address so we know it's you.")
            elif not password:
                st.warning("Enter your password to sign in.")
            else:
                is_valid, _error = validate_demo_login(email, password)
                if is_valid:
                    st.session_state.parent_authenticated = True
                    st.session_state.parent_email = email.strip()
                    st.session_state.user_role = "parent"
                    st.session_state.app_view = "parent_app"
                    st.rerun()
                else:
                    st.warning(
                        "That email or password didn't match. "
                        "Check your details and have another go."
                    )

        if st.button("Back", key="auth_back", use_container_width=True):
            st.session_state.app_view = "welcome"
            st.rerun()
