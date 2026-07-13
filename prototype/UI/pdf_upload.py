"""PDF upload and confirmation UI for parents."""

import streamlit as st

from models.weekly_list import WeeklyList
from services.pdf_service import (
    PdfValidationError,
    build_weekly_list_draft,
)
from services.storage_service import save_weekly_list


def render_pdf_upload():
    with st.container(border=True):
        st.markdown("#### Upload spelling list")
        st.caption(
            "Name your PDF like **Term 1 - Week 3.pdf**. "
            "Sample files are in the repository `demo/fixtures/` folder."
        )

        uploaded_file = st.file_uploader(
            "Weekly spelling-list PDF",
            type=["pdf"],
            label_visibility="collapsed",
        )

    if uploaded_file is None:
        if "pdf_draft" in st.session_state:
            del st.session_state["pdf_draft"]
        return

    if st.session_state.get("pdf_upload_name") != uploaded_file.name:
        try:
            st.session_state.pdf_draft = build_weekly_list_draft(
                uploaded_file.name,
                uploaded_file.getvalue(),
            )
            st.session_state.pdf_upload_name = uploaded_file.name
        except PdfValidationError as error:
            st.error(str(error))
            return

    draft = st.session_state.get("pdf_draft")
    if draft is None:
        return

    st.success("PDF uploaded — review the words below, then save.")

    with st.container(border=True):
        st.markdown("#### Confirm spelling list")
        st.write(f"**Term:** {draft.term_details}")
        st.write(f"**Week:** {draft.week_details}")

        edited_words_text = st.text_area(
            "Spelling words",
            value="\n".join(draft.words),
            help="One word per line. Edit if needed before saving.",
        )

        confirm_column, cancel_column = st.columns(2)
        with confirm_column:
            if st.button("Save list", use_container_width=True, type="primary"):
                edited_words = [
                    word.strip()
                    for word in edited_words_text.splitlines()
                    if word.strip()
                ]

                if not edited_words:
                    st.error("Please keep at least one spelling word.")
                else:
                    weekly_list = WeeklyList(
                        term_details=draft.term_details,
                        week_details=draft.week_details,
                        words=edited_words,
                    )
                    save_weekly_list(weekly_list)
                    del st.session_state["pdf_draft"]
                    del st.session_state["pdf_upload_name"]
                    st.session_state.show_pdf_upload = False
                    st.success(
                        f"List saved for {draft.term_details} · "
                        f"{draft.week_details}."
                    )
                    st.rerun()

        with cancel_column:
            if st.button("Cancel", use_container_width=True):
                del st.session_state["pdf_draft"]
                del st.session_state["pdf_upload_name"]
                st.session_state.show_pdf_upload = False
                st.rerun()
