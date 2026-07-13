"""Persist and update weekly practice progress."""

import json
from datetime import datetime, timezone
from pathlib import Path

from models.word_progress import WordProgress
from models.weekly_progress import PracticeSession, WeeklyProgress

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROGRESS_DIR = PROJECT_ROOT / "data" / "progress"
PROGRESS_DIR.mkdir(parents=True, exist_ok=True)


def _build_progress_path(term_details, week_details):
    safe_term = term_details.strip().replace(" ", "_")
    safe_week = week_details.strip().replace(" ", "_")
    return PROGRESS_DIR / f"{safe_term}_{safe_week}.json"


def _now_iso():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _normalize_word(word):
    return word.strip().lower()


def _create_word_results(words):
    return {
        _normalize_word(word): WordProgress(word=word)
        for word in words
    }


def load_weekly_progress(term_details, week_details):
    file_path = _build_progress_path(term_details, week_details)
    if not file_path.exists():
        return None

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return WeeklyProgress.from_dict(data)


def save_weekly_progress(progress):
    file_path = _build_progress_path(
        progress.term_details,
        progress.week_details,
    )

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(progress.to_dict(), file, indent=4)


def _get_or_create_progress(term_details, week_details, words):
    progress = load_weekly_progress(term_details, week_details)
    if progress is None:
        progress = WeeklyProgress(
            term_details=term_details,
            week_details=week_details,
            total_words=len(words),
        )
    else:
        progress.total_words = len(words)

    return progress


def get_active_session(term_details, week_details):
    progress = load_weekly_progress(term_details, week_details)
    if progress is None:
        return None

    latest_session = progress.latest_session()
    if latest_session and not latest_session.completed:
        return latest_session

    return None


def start_session(term_details, week_details, words):
    progress = _get_or_create_progress(term_details, week_details, words)
    session = PracticeSession(
        session_id=_now_iso(),
        started_at=_now_iso(),
        word_results=_create_word_results(words),
    )
    progress.sessions.append(session)
    save_weekly_progress(progress)
    return session


def get_or_create_active_session(term_details, week_details, words):
    active_session = get_active_session(term_details, week_details)
    if active_session:
        return active_session

    return start_session(term_details, week_details, words)


def _get_word_progress(session, word):
    word_key = _normalize_word(word)
    if word_key not in session.word_results:
        session.word_results[word_key] = WordProgress(word=word)
    return session.word_results[word_key]


def record_attempt(term_details, week_details, word, is_correct, words):
    session = get_or_create_active_session(
        term_details,
        week_details,
        words,
    )
    progress = load_weekly_progress(term_details, week_details)
    word_progress = _get_word_progress(session, word)
    word_progress.attempts += 1

    if is_correct and not word_progress.answered_correctly:
        word_progress.answered_correctly = True
        word_progress.first_correct_attempt = word_progress.attempts

    save_weekly_progress(progress)
    return word_progress


def record_hint(term_details, week_details, word, words):
    session = get_or_create_active_session(
        term_details,
        week_details,
        words,
    )
    progress = load_weekly_progress(term_details, week_details)
    word_progress = _get_word_progress(session, word)
    word_progress.hints_used += 1
    save_weekly_progress(progress)
    return word_progress


def complete_session(term_details, week_details):
    progress = load_weekly_progress(term_details, week_details)
    if progress is None:
        return None

    active_session = get_active_session(term_details, week_details)
    if active_session is None:
        return None

    active_session.completed = True
    active_session.completed_at = _now_iso()
    save_weekly_progress(progress)
    return active_session


def reset_session(term_details, week_details, words):
    progress = _get_or_create_progress(term_details, week_details, words)
    active_session = get_active_session(term_details, week_details)

    if active_session and not active_session.completed:
        active_session.completed = True
        active_session.completed_at = _now_iso()

    return start_session(term_details, week_details, words)
