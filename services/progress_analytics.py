"""Progress analytics for the Parent Dashboard."""

import re

from services.storage_service import list_weekly_lists


def _parse_week_number(week_details):
    match = re.search(r"(\d+)", week_details)
    if not match:
        return None
    return int(match.group(1))


def get_weekly_score(session, total_words):
    if session is None:
        return 0

    correct_count = sum(
        1
        for word_progress in session.word_results.values()
        if word_progress.answered_correctly
    )
    return correct_count


def get_completion_status(session, total_words):
    if session is None:
        return "Not started"

    if session.completed:
        return "Complete"

    if session.word_results and any(
        word_progress.attempts > 0
        for word_progress in session.word_results.values()
    ):
        return "In progress"

    return "Not started"


def get_mastered_words(session):
    if session is None:
        return []

    mastered_words = []
    for word_progress in session.word_results.values():
        if (
            word_progress.answered_correctly
            and word_progress.first_correct_attempt == 1
            and word_progress.hints_used == 0
        ):
            mastered_words.append(word_progress.word)

    return mastered_words


def is_struggled_word(word_progress):
    if not word_progress.answered_correctly:
        return True

    if word_progress.hints_used >= 1:
        return True

    if (
        word_progress.first_correct_attempt is not None
        and word_progress.first_correct_attempt > 1
    ):
        return True

    return False


def get_struggled_words(session):
    if session is None:
        return []

    return [
        word_progress.word
        for word_progress in session.word_results.values()
        if is_struggled_word(word_progress)
    ]


def get_previous_week_list(term_details, week_details):
    current_week_number = _parse_week_number(week_details)
    weekly_lists = list_weekly_lists()

    if current_week_number is not None:
        target_week_number = current_week_number - 1
        for weekly_list in weekly_lists:
            if weekly_list.term_details != term_details:
                continue

            week_number = _parse_week_number(weekly_list.week_details)
            if week_number == target_week_number:
                return weekly_list

    same_term_lists = [
        weekly_list
        for weekly_list in weekly_lists
        if weekly_list.term_details == term_details
        and weekly_list.week_details != week_details
    ]

    if not same_term_lists:
        return None

    return same_term_lists[-1]


def compare_with_previous_week(current_session, previous_session, total_words):
    current_score = get_weekly_score(current_session, total_words)
    previous_score = get_weekly_score(previous_session, total_words)

    if previous_session is None:
        return {
            "previous_week_details": None,
            "previous_score": None,
            "current_score": current_score,
            "score_delta": None,
        }

    return {
        "previous_week_details": None,
        "previous_score": previous_score,
        "current_score": current_score,
        "score_delta": current_score - previous_score,
    }


def get_progress_trend(weekly_progress, limit=5):
    if weekly_progress is None:
        return []

    completed_sessions = [
        session
        for session in weekly_progress.sessions
        if session.completed
    ]

    trend = []
    for session in completed_sessions[-limit:]:
        completed_label = _format_trend_date(session.completed_at)
        trend.append(
            {
                "session_id": session.session_id,
                "score": get_weekly_score(
                    session,
                    weekly_progress.total_words,
                ),
                "completed_at": completed_label,
            }
        )

    return trend


def _format_trend_date(iso_timestamp):
    if not iso_timestamp:
        return "Recently"

    try:
        date_part = iso_timestamp.split("T")[0]
        year, month, day = date_part.split("-")
        months = (
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun",
            "Jul",
            "Aug",
            "Sep",
            "Oct",
            "Nov",
            "Dec",
        )
        return f"{int(day)} {months[int(month) - 1]}"
    except (ValueError, IndexError):
        return iso_timestamp


def build_dashboard_summary(
    weekly_progress,
    session,
    previous_session,
    previous_week_details=None,
):
    total_words = weekly_progress.total_words if weekly_progress else 0
    current_score = get_weekly_score(session, total_words)
    comparison = compare_with_previous_week(
        session,
        previous_session,
        total_words,
    )
    comparison["previous_week_details"] = previous_week_details

    return {
        "weekly_score": current_score,
        "total_words": total_words,
        "completion_status": get_completion_status(session, total_words),
        "mastered_words": get_mastered_words(session),
        "struggled_words": get_struggled_words(session),
        "score_delta": comparison["score_delta"],
        "previous_score": comparison["previous_score"],
        "previous_week_details": previous_week_details,
        "progress_trend": get_progress_trend(weekly_progress),
        "word_results": session.word_results if session else {},
    }
