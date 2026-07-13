"""Demo mode helpers and demo data seeding."""

import json
import os
import shutil
from pathlib import Path

from models.weekly_list import WeeklyList
from models.word_progress import WordProgress
from models.weekly_progress import PracticeSession, WeeklyProgress
from services.storage_service import save_weekly_list
from services.progress_service import save_weekly_progress

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = PROJECT_ROOT.parent
DATA_DIR = PROJECT_ROOT / "data"
PROGRESS_DIR = DATA_DIR / "progress"
FIXTURES_DIR = REPO_ROOT / "demo" / "fixtures"


DEMO_LISTS = {
    "Week 1": [
        "apple",
        "orange",
        "friend",
        "school",
        "because",
        "beautiful",
        "different",
        "animal",
        "little",
        "people",
    ],
    "Week 2": [
        "country",
        "through",
        "thought",
        "laugh",
        "enough",
        "beautiful",
        "important",
        "answer",
        "clothes",
        "busy",
    ],
    "Week 3": [
        "knowledge",
        "environment",
        "responsibility",
        "necessary",
        "separate",
        "rhythm",
        "government",
        "opportunity",
        "excellent",
        "language",
    ],
}


def is_demo_mode():
    env_value = os.environ.get("SPELLCOACH_DEMO_MODE", "").strip().lower()
    if env_value in {"0", "false", "no"}:
        return False
    if env_value in {"1", "true", "yes"}:
        return True
    return True


def _word_result(word, attempts, hints, correct, first_correct):
    return WordProgress(
        word=word,
        attempts=attempts,
        hints_used=hints,
        answered_correctly=correct,
        first_correct_attempt=first_correct,
    ).to_dict()


def _build_week1_progress():
    words = DEMO_LISTS["Week 1"]
    results = {
        "apple": _word_result("apple", 1, 0, True, 1),
        "orange": _word_result("orange", 1, 0, True, 1),
        "friend": _word_result("friend", 1, 0, True, 1),
        "school": _word_result("school", 1, 0, True, 1),
        "because": _word_result("because", 1, 0, True, 1),
        "beautiful": _word_result("beautiful", 3, 1, True, 3),
        "different": _word_result("different", 1, 0, True, 1),
        "animal": _word_result("animal", 1, 0, True, 1),
        "little": _word_result("little", 1, 0, True, 1),
        "people": _word_result("people", 1, 0, True, 1),
    }
    session = PracticeSession(
        session_id="2026-07-01T10:00:00+00:00",
        started_at="2026-07-01T10:00:00+00:00",
        completed_at="2026-07-01T10:25:00+00:00",
        completed=True,
        word_results={
            key: WordProgress.from_dict(value)
            for key, value in results.items()
        },
    )
    return WeeklyProgress("Term 1", "Week 1", len(words), [session])


def _build_week2_progress():
    words = DEMO_LISTS["Week 2"]
    results = {
        "country": _word_result("country", 1, 0, True, 1),
        "through": _word_result("through", 3, 1, True, 3),
        "thought": _word_result("thought", 2, 0, True, 2),
        "laugh": _word_result("laugh", 1, 0, True, 1),
        "enough": _word_result("enough", 3, 1, True, 3),
        "beautiful": _word_result("beautiful", 1, 0, True, 1),
        "important": _word_result("important", 1, 0, True, 1),
        "answer": _word_result("answer", 2, 0, True, 2),
        "clothes": _word_result("clothes", 1, 0, True, 1),
        "busy": _word_result("busy", 1, 0, True, 1),
    }
    session = PracticeSession(
        session_id="2026-07-08T10:00:00+00:00",
        started_at="2026-07-08T10:00:00+00:00",
        completed_at="2026-07-08T10:28:00+00:00",
        completed=True,
        word_results={
            key: WordProgress.from_dict(value)
            for key, value in results.items()
        },
    )
    return WeeklyProgress("Term 1", "Week 2", len(words), [session])


def _build_week3_progress():
    words = DEMO_LISTS["Week 3"]
    session_one = PracticeSession(
        session_id="2026-07-10T10:00:00+00:00",
        started_at="2026-07-10T10:00:00+00:00",
        completed_at="2026-07-10T10:20:00+00:00",
        completed=True,
        word_results={
            "knowledge": WordProgress.from_dict(_word_result("knowledge", 1, 0, True, 1)),
            "environment": WordProgress.from_dict(_word_result("environment", 2, 0, True, 2)),
            "responsibility": WordProgress.from_dict(_word_result("responsibility", 2, 1, False, None)),
            "necessary": WordProgress.from_dict(_word_result("necessary", 2, 0, False, None)),
            "separate": WordProgress.from_dict(_word_result("separate", 1, 0, True, 1)),
            "rhythm": WordProgress.from_dict(_word_result("rhythm", 2, 1, False, None)),
            "government": WordProgress.from_dict(_word_result("government", 1, 0, True, 1)),
            "opportunity": WordProgress.from_dict(_word_result("opportunity", 2, 0, True, 2)),
            "excellent": WordProgress.from_dict(_word_result("excellent", 1, 0, True, 1)),
            "language": WordProgress.from_dict(_word_result("language", 1, 0, False, None)),
        },
    )
    session_two = PracticeSession(
        session_id="2026-07-12T16:00:00+00:00",
        started_at="2026-07-12T16:00:00+00:00",
        completed_at="2026-07-12T16:24:00+00:00",
        completed=True,
        word_results={
            "knowledge": WordProgress.from_dict(_word_result("knowledge", 1, 0, True, 1)),
            "environment": WordProgress.from_dict(_word_result("environment", 1, 0, True, 1)),
            "responsibility": WordProgress.from_dict(_word_result("responsibility", 3, 1, False, None)),
            "necessary": WordProgress.from_dict(_word_result("necessary", 3, 1, False, None)),
            "separate": WordProgress.from_dict(_word_result("separate", 1, 0, True, 1)),
            "rhythm": WordProgress.from_dict(_word_result("rhythm", 3, 1, False, None)),
            "government": WordProgress.from_dict(_word_result("government", 1, 0, True, 1)),
            "opportunity": WordProgress.from_dict(_word_result("opportunity", 2, 0, True, 2)),
            "excellent": WordProgress.from_dict(_word_result("excellent", 1, 0, True, 1)),
            "language": WordProgress.from_dict(_word_result("language", 2, 0, False, None)),
        },
    )
    return WeeklyProgress(
        "Term 1",
        "Week 3",
        len(words),
        [session_one, session_two],
    )


def seed_demo_data():
    DATA_DIR.mkdir(exist_ok=True)
    PROGRESS_DIR.mkdir(parents=True, exist_ok=True)

    for week_label, words in DEMO_LISTS.items():
        save_weekly_list(
            WeeklyList(
                term_details="Term 1",
                week_details=week_label,
                words=words,
            )
        )

    save_weekly_progress(_build_week1_progress())
    save_weekly_progress(_build_week2_progress())
    save_weekly_progress(_build_week3_progress())

    generate_fixture_pdfs()


def generate_fixture_pdfs():
    from fpdf import FPDF
    from fpdf.enums import XPos, YPos

    FIXTURES_DIR.mkdir(parents=True, exist_ok=True)

    for week_label, words in DEMO_LISTS.items():
        filename = f"Term 1 - {week_label}.pdf"
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=20)
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 18)
        pdf.cell(
            0,
            12,
            "Weekly Spelling List",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        pdf.set_font("Helvetica", size=13)
        pdf.cell(
            0,
            10,
            f"Term 1 - {week_label}",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        pdf.ln(6)
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(
            0,
            8,
            "Spelling words:",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        pdf.set_font("Helvetica", size=12)
        for index, word in enumerate(words, start=1):
            pdf.cell(
                0,
                8,
                f"{index}. {word}",
                new_x=XPos.LMARGIN,
                new_y=YPos.NEXT,
            )

        output_path = FIXTURES_DIR / filename
        output_path.write_bytes(pdf.output())


def reset_demo_data():
    for file_path in DATA_DIR.glob("*.json"):
        file_path.unlink()

    if PROGRESS_DIR.exists():
        shutil.rmtree(PROGRESS_DIR)

    seed_demo_data()
