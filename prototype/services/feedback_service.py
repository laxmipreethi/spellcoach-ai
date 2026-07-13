"""Child-friendly feedback combining encouragement and error education."""

import random

from services.error_classifier import classify_error, get_error_education


CORRECT_TITLES = (
    "Brilliant spelling!",
    "You got it!",
    "Fantastic focus!",
    "Excellent work!",
    "You remembered every letter!",
    "That was a strong try!",
    "You are building great spelling skills!",
    "Amazing effort!",
)

CORRECT_MESSAGES = (
    "Keep that brilliant focus going.",
    "Your careful spelling is really paying off.",
    "You should feel proud of that one.",
    "One more word closer to mastery.",
    "Wonderful — you listened to every sound.",
)


def get_correct_feedback(word):
    return {
        "type": "success",
        "title": random.choice(CORRECT_TITLES),
        "emoji": "🌟",
        "message": random.choice(CORRECT_MESSAGES),
        "word": word,
    }


def get_incorrect_feedback(expected, actual):
    error_type = classify_error(expected, actual)
    education = get_error_education(error_type)
    return {
        "type": "learn",
        "error_type": error_type,
        "title": education["title"],
        "emoji": education["emoji"],
        "message": education["message"],
        "tip": education["tip"],
        "expected": expected,
        "actual": actual,
    }
