import streamlit as st

from models.weekly_list import WeeklyList
from services.storage_service import save_weekly_list


def render_parent_setup():
    with st.expander(
        "➕ Add or update a spelling list",
        expanded=False,
    ):
        st.markdown(
            "Add this week's spelling words from your child's school list."
        )

        term_details = st.text_input(
            "Term name",
            placeholder="Example: Term 1",
        )
        st.caption("Example: Term 1, Term 2")

        week_details = st.text_input(
            "Week name",
            placeholder="Example: Week 2",
        )
        st.caption("Example: Week 1, Week 4")

        weekly_words_text = st.text_area(
            "Paste this week's spelling words, one word per line"
        )
        st.caption(
            "One word per line. You can paste from an email or note."
        )

        if st.button("Save Weekly List"):
            entered_words = [
                word.strip()
                for word in weekly_words_text.splitlines()
                if word.strip()
            ]

            if not term_details.strip():
                st.error("Please enter a term name.")

            elif not week_details.strip():
                st.error("Please enter a week name.")

            elif not entered_words:
                st.error("Please enter at least one spelling word.")

            else:
                weekly_list = WeeklyList(
                    term_details=term_details.strip(),
                    week_details=week_details.strip(),
                    words=entered_words,
                )

                save_weekly_list(weekly_list)

                st.success("Weekly spelling list saved.")
                st.rerun()
