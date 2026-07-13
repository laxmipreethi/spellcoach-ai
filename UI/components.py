"""Reusable SpellCoach AI UI — native Streamlit only (design system v1)."""

import altair as alt
import pandas as pd
import streamlit as st

PARENT_ACCENT = "#4A90E2"
CHILD_ACCENT = "#2F9E6A"


def _badge_color(chip_class):
    if "success" in chip_class:
        return "green"
    if "warning" in chip_class:
        return "orange"
    return "blue"


def _sanitize_badge_label(word):
    return word.replace("[", "").replace("]", "")


def render_demo_badge():
    st.caption("Live demo")


def render_child_header(term_name=None, week_name=None):
    st.title("SpellCoach AI")
    if term_name and week_name:
        st.caption(f"{term_name} · {week_name}")
    else:
        st.caption("Let's practise spelling together.")


def render_dashboard_header(term_name, week_name, summary_text):
    with st.container(border=True):
        st.subheader(f"{term_name} · {week_name}")
        st.caption(summary_text)


def render_empty_state(icon, title, body):
    with st.container(border=True):
        st.subheader(f"{icon} {title}")
        st.write(body)


def render_mode_header(mode_icon, mode_name, term_name, week_name):
    st.caption(f"{mode_icon} {mode_name}")


def render_word_hero(word, *, learning=False):
    st.header(word)


def render_word_grid(words, selected_word):
    if not words:
        return

    badge_parts = []
    for word in words:
        label = _sanitize_badge_label(word)
        if word == selected_word:
            badge_parts.append(f":blue-badge[{label}]")
        else:
            badge_parts.append(f":gray-badge[{label}]")

    st.markdown(" ".join(badge_parts))


def render_progress_header(current, total, score):
    left, right = st.columns(2)
    with left:
        st.caption(f"Word {current} of {total}")
    with right:
        st.caption(f"Score · {score}")


def render_feedback_success(feedback):
    st.success(f"{feedback['emoji']} **{feedback['title']}**  \n{feedback['message']}")


def render_feedback_learn(feedback):
    st.info(
        f"{feedback['emoji']} **{feedback['title']}**  \n"
        f"{feedback['message']}  \n"
        f"Tip: {feedback['tip']}"
    )


def render_hint_bubble(hint_data):
    st.warning(
        f"**Hint {hint_data['level']}** · {hint_data['emoji']} "
        f"**{hint_data['title']}**  \n{hint_data['text']}"
    )


def render_completion_screen(
    score,
    total,
    message,
    mastered_words,
    struggled_words,
):
    with st.container(border=True):
        st.subheader("You did it!")
        st.metric("Words correct", f"{score} / {total}")
        st.write(message)

    st.markdown("**Mastered this round**")
    render_word_chips(mastered_words, chip_class="sc-chip sc-chip-success")

    st.markdown("**Keep practising**")
    render_word_chips(struggled_words, chip_class="sc-chip sc-chip-warning")


def render_word_chips_html(words, chip_class="sc-chip"):
    if not words:
        return ""

    color = _badge_color(chip_class)
    return " ".join(
        f":{color}-badge[{_sanitize_badge_label(word)}]"
        for word in words
    )


def render_word_chips(words, chip_class="sc-chip", *, caption=None):
    if caption:
        st.caption(caption)

    if not words:
        st.caption("None yet — keep practising!")
        return

    st.markdown(render_word_chips_html(words, chip_class))


def render_metric_card(label, value, delta_text=None, delta_up=None):
    if delta_text is None:
        st.metric(label, value)
        return

    if delta_up is True:
        delta = delta_text
    elif delta_up is False:
        delta = delta_text
    else:
        delta = delta_text

    st.metric(label, value, delta=delta)


def render_insight_summary(text):
    with st.container(border=True):
        st.caption("Insight")
        st.write(text)


def render_progress_chart_session(trend_points, total_words):
    if not trend_points:
        st.caption("Complete a practice session to see your trend.")
        return

    frame = pd.DataFrame(
        {
            "Session": [
                f"Session {index + 1}"
                for index in range(len(trend_points))
            ],
            "Score": [point["score"] for point in trend_points],
        }
    )

    chart = (
        alt.Chart(frame)
        .mark_bar(
            color=PARENT_ACCENT,
            cornerRadiusTopLeft=6,
            cornerRadiusTopRight=6,
        )
        .encode(
            x=alt.X("Session:N", title="Practice session"),
            y=alt.Y(
                "Score:Q",
                title="Words spelled correctly",
                scale=alt.Scale(domain=[0, total_words]),
            ),
            tooltip=[
                alt.Tooltip("Session:N"),
                alt.Tooltip("Score:Q", title="Correct words"),
            ],
        )
        .properties(height=240)
    )

    st.altair_chart(chart, use_container_width=True)


def render_progress_chart_weeks(week_points):
    if not week_points:
        st.caption(
            "Progress across weeks will appear after the first practice sessions."
        )
        return

    frame = pd.DataFrame(
        {
            "Week": [point["week"] for point in week_points],
            "Score": [point["score"] for point in week_points],
            "Total": [point["total"] for point in week_points],
        }
    )

    chart = (
        alt.Chart(frame)
        .mark_bar(
            color=PARENT_ACCENT,
            cornerRadiusTopLeft=6,
            cornerRadiusTopRight=6,
        )
        .encode(
            x=alt.X("Week:N", title="Week", sort=None),
            y=alt.Y("Score:Q", title="Words spelled correctly"),
            tooltip=[
                alt.Tooltip("Week:N"),
                alt.Tooltip("Score:Q", title="Correct"),
                alt.Tooltip("Total:Q", title="Total words"),
            ],
        )
        .properties(height=240)
    )

    st.altair_chart(chart, use_container_width=True)
