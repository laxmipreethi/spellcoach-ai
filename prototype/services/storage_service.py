import json
import re
from pathlib import Path

from models.weekly_list import WeeklyList


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)


def _build_file_path(term_details, week_details):
    safe_term = term_details.strip().replace(" ", "_")
    safe_week = week_details.strip().replace(" ", "_")

    return DATA_DIR / f"{safe_term}_{safe_week}.json"


def _week_number(week_details):
    match = re.search(r"(\d+)", week_details)
    if not match:
        return 0
    return int(match.group(1))


def save_weekly_list(weekly_list):
    file_path = _build_file_path(
        weekly_list.term_details,
        weekly_list.week_details,
    )

    data = {
        "term_details": weekly_list.term_details,
        "week_details": weekly_list.week_details,
        "words": weekly_list.words,
    }

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_weekly_list(term_details, week_details):
    file_path = _build_file_path(
        term_details,
        week_details,
    )

    if not file_path.exists():
        return None

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return WeeklyList(
        term_details=data.get("term_details", "Term 1"),
        week_details=data["week_details"],
        words=data["words"],
    )


def update_weekly_list(weekly_list):
    save_weekly_list(weekly_list)


def delete_weekly_list(term_details, week_details):
    file_path = _build_file_path(
        term_details,
        week_details,
    )

    if file_path.exists():
        file_path.unlink()


def list_weekly_lists():
    weekly_lists = []

    sorted_files = sorted(
        DATA_DIR.glob("*.json"),
        key=lambda file_path: (
            file_path.stat().st_mtime,
        ),
        reverse=True,
    )

    for file_path in sorted_files:
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            weekly_lists.append(
                WeeklyList(
                    term_details=data.get("term_details", "Term 1"),
                    week_details=data["week_details"],
                    words=data["words"],
                )
            )

        except (json.JSONDecodeError, KeyError, TypeError):
            continue

    weekly_lists.sort(
        key=lambda weekly_list: (
            weekly_list.term_details,
            _week_number(weekly_list.week_details),
        )
    )

    return weekly_lists