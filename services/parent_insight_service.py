"""Deterministic parent insight summaries built from progress data."""

from services.progress_analytics import (
    get_struggled_words,
)
from services.storage_service import list_weekly_lists
from services.progress_service import load_weekly_progress
from services.progress_analytics import get_weekly_score


def _dominant_error_pattern(struggled_words):
    if not struggled_words:
        return "steady progress across the list"

    patterns = {
        "silent_letter": 0,
        "vowel_error": 0,
        "letter_omission": 0,
        "transposition": 0,
        "double_consonant": 0,
    }

    silent_words = {"through", "thought", "enough", "knowledge", "rhythm", "laugh"}
    vowel_words = {"beautiful", "necessary", "separate", "environment", "responsibility"}

    for word in struggled_words:
        lower_word = word.lower()
        if lower_word in silent_words:
            patterns["silent_letter"] += 1
        elif lower_word in vowel_words:
            patterns["vowel_error"] += 1
        elif len(lower_word) >= 8:
            patterns["letter_omission"] += 1

    top_pattern = max(patterns, key=patterns.get)
    if patterns[top_pattern] == 0:
        return "tricky spellings that needed more than one try"

    labels = {
        "silent_letter": "silent letters and vowel combinations",
        "vowel_error": "vowel patterns",
        "letter_omission": "missing letters in longer words",
        "transposition": "letter swaps",
        "double_consonant": "double-letter patterns",
    }
    return labels.get(top_pattern, "tricky spellings")


def build_parent_insight(summary, week_details):
    weekly_score = summary["weekly_score"]
    total_words = summary["total_words"]
    mastered_words = summary["mastered_words"]
    struggled_words = summary["struggled_words"]
    mastered_count = len(mastered_words)
    pattern = _dominant_error_pattern(struggled_words)

    focus_words = ", ".join(f"'{word}'" for word in struggled_words[:3])
    if not focus_words:
        focus_words = "none this week — brilliant work"

    return (
        f"This week, {mastered_count} of {total_words} words were mastered "
        f"with a score of {weekly_score} / {total_words}. "
        f"{pattern.capitalize()} caused the most difficulty. "
        f"Focus on {focus_words} for the next practice session."
    )


def get_word_detail_label(word_progress):
    if (
        word_progress.answered_correctly
        and word_progress.first_correct_attempt == 1
        and word_progress.hints_used == 0
    ):
        return "Mastered"

    if word_progress.answered_correctly:
        if word_progress.hints_used:
            return "Correct after hints"
        return "Correct with practice"

    if word_progress.hints_used:
        return "Used hints — keep practising"

    return "Needs practice"


def get_cross_week_scores():
    weekly_lists = list_weekly_lists()
    points = []

    for weekly_list in weekly_lists:
        progress = load_weekly_progress(
            weekly_list.term_details,
            weekly_list.week_details,
        )
        if progress is None:
            continue

        session = progress.latest_completed_session()
        if session is None:
            continue

        points.append(
            {
                "week": weekly_list.week_details,
                "score": get_weekly_score(session, progress.total_words),
                "total": progress.total_words,
            }
        )

    return points
