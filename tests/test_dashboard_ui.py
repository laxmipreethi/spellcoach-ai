"""Tests for dashboard UI helpers."""

from UI.components import render_word_chips_html
from services.feedback_service import get_incorrect_feedback
from services.parent_insight_service import build_parent_insight


def test_word_chips_render_separately():
    html_output = render_word_chips_html(
        ["because", "friend", "people"],
        chip_class="sc-chip sc-chip-success",
    )

    assert "because" in html_output
    assert "friend" in html_output
    assert "people" in html_output
    assert "becausefriend" not in html_output
    assert ":green-badge" in html_output


def test_no_literal_closing_div_in_chip_helper():
    html_output = render_word_chips_html(["school"], "sc-chip")
    assert "</div>" not in html_output


def test_vowel_error_message_is_child_friendly():
    feedback = get_incorrect_feedback("beautiful", "beatiful")
    combined = f"{feedback['title']} {feedback['message']}".lower()
    assert "wrong" not in combined
    assert "failed" not in combined
    assert "bad" not in combined
    assert feedback["message"]


def test_each_error_classification_returns_message():
    samples = [
        ("friend", "freind"),
        ("school", "schol"),
        ("school", "schooll"),
        ("beautiful", "beatiful"),
        ("through", "throuh"),
    ]
    for expected, actual in samples:
        feedback = get_incorrect_feedback(expected, actual)
        assert feedback["message"]
        assert feedback["tip"]


def test_parent_insight_uses_progress_summary():
    summary = {
        "weekly_score": 6,
        "total_words": 10,
        "mastered_words": ["knowledge", "environment"],
        "struggled_words": ["responsibility", "necessary", "rhythm"],
    }
    insight = build_parent_insight(summary, "Week 3")
    assert "6" in insight
    assert "responsibility" in insight
