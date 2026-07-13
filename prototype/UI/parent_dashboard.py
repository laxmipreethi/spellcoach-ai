"""Parent Dashboard — upload, progress, and analytics."""

import streamlit as st

from UI.components import (
    render_dashboard_header,
    render_empty_state,
    render_insight_summary,
    render_metric_card,
    render_progress_chart_session,
    render_progress_chart_weeks,
    render_word_chips,
)
from UI.pdf_upload import render_pdf_upload
from services.parent_insight_service import (
    build_parent_insight,
    get_cross_week_scores,
    get_word_detail_label,
)
from services.progress_analytics import (
    build_dashboard_summary,
    get_mastered_words,
    get_previous_week_list,
)
from services.progress_service import load_weekly_progress
from services.storage_service import list_weekly_lists


def render_parent_dashboard():
    weekly_lists = list_weekly_lists()

    if not weekly_lists:
        render_empty_state(
            "📚",
            "No spelling lists yet",
            "Upload this week's PDF to get started — sample files are in ../demo/fixtures/.",
        )
        render_pdf_upload()
        return

    list_labels = [
        f"{weekly_list.term_details} · {weekly_list.week_details}"
        for weekly_list in weekly_lists
    ]

    selected_label = st.selectbox(
        "View progress for",
        list_labels,
        index=len(list_labels) - 1,
    )

    selected_index = list_labels.index(selected_label)
    selected_list = weekly_lists[selected_index]

    weekly_progress = load_weekly_progress(
        selected_list.term_details,
        selected_list.week_details,
    )

    session = None
    if weekly_progress is not None:
        session = (
            weekly_progress.latest_completed_session()
            or weekly_progress.latest_session()
        )

    previous_week_list = get_previous_week_list(
        selected_list.term_details,
        selected_list.week_details,
    )

    previous_session = None
    if previous_week_list is not None:
        previous_progress = load_weekly_progress(
            previous_week_list.term_details,
            previous_week_list.week_details,
        )
        if previous_progress is not None:
            previous_session = previous_progress.latest_completed_session()

    summary = build_dashboard_summary(
        weekly_progress,
        session,
        previous_session,
        previous_week_details=(
            previous_week_list.week_details
            if previous_week_list
            else None
        ),
    )

    mastered_count = len(summary["mastered_words"])
    header_summary = (
        f"{summary['weekly_score']} of {summary['total_words']} words correct · "
        f"{mastered_count} mastered · {summary['completion_status']}"
    )
    render_dashboard_header(
        selected_list.term_details,
        selected_list.week_details,
        header_summary,
    )

    upload_column, _ = st.columns([1, 2])
    with upload_column:
        if st.button("Upload weekly list", type="primary", use_container_width=True):
            st.session_state.show_pdf_upload = True

    if st.session_state.get("show_pdf_upload"):
        render_pdf_upload()
        st.divider()

    if session is None:
        render_empty_state(
            "⭐",
            "No practice yet this week",
            "When your child tries Practice Mode, progress will appear here.",
        )
        return

    insight_text = build_parent_insight(summary, selected_list.week_details)
    render_insight_summary(insight_text)

    score_column, status_column, mastered_column, delta_column = st.columns(4)
    with score_column:
        render_metric_card(
            "Weekly score",
            f"{summary['weekly_score']} / {summary['total_words']}",
        )
    with status_column:
        render_metric_card("Completion", summary["completion_status"])
    with mastered_column:
        render_metric_card("Mastered", str(mastered_count))
    with delta_column:
        if summary["score_delta"] is None:
            render_metric_card("Score change", "—")
        else:
            delta = summary["score_delta"]
            prefix = "+" if delta > 0 else ""
            render_metric_card(
                "Score change",
                f"{prefix}{delta}",
                delta_text=(
                    f"vs {summary['previous_week_details']}"
                    if summary["previous_week_details"]
                    else "vs last week"
                ),
                delta_up=delta > 0 if delta != 0 else None,
            )

    st.markdown("### Words to practise again")
    render_word_chips(
        summary["struggled_words"],
        chip_class="sc-chip sc-chip-warning",
        caption="A little more practice will help these words stick.",
    )

    st.markdown("### Mastered words")
    render_word_chips(
        summary["mastered_words"],
        chip_class="sc-chip sc-chip-success",
        caption="These words were spelled confidently on the first try.",
    )

    trend_column, week_column = st.columns(2)
    with trend_column:
        with st.container(border=True):
            st.markdown("#### This week's sessions")
            render_progress_chart_session(
                summary["progress_trend"],
                summary["total_words"],
            )

    with week_column:
        with st.container(border=True):
            st.markdown("#### Progress across weeks")
            render_progress_chart_weeks(get_cross_week_scores())

    if summary["word_results"]:
        st.markdown("### Word details")
        rows = []
        for word_progress in summary["word_results"].values():
            rows.append(
                {
                    "Word": word_progress.word,
                    "Attempts": word_progress.attempts,
                    "Hints": word_progress.hints_used,
                    "Result": get_word_detail_label(word_progress),
                }
            )
        st.dataframe(rows, use_container_width=True, hide_index=True)
