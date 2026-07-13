"""Deterministic spelling-error classification for child-friendly feedback."""

import re
from difflib import SequenceMatcher


ERROR_TYPES = (
    "letter_omission",
    "letter_addition",
    "transposition",
    "vowel_error",
    "double_consonant",
    "silent_letter",
    "prefix_suffix",
    "word_boundary",
    "unknown",
)

SILENT_LETTER_WORDS = {
    "through",
    "thought",
    "enough",
    "laugh",
    "knowledge",
    "rhythm",
    "answer",
    "clothes",
}

COMMON_PREFIXES = ("un", "re", "pre", "dis", "mis")
COMMON_SUFFIXES = ("ing", "ed", "ly", "ful", "less", "ness", "ment", "tion")


def normalize_spelling(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def _levenshtein(left, right):
    if len(left) < len(right):
        return _levenshtein(right, left)
    if not right:
        return len(left)

    previous_row = list(range(len(right) + 1))
    for index, left_char in enumerate(left):
        current_row = [index + 1]
        for col_index, right_char in enumerate(right):
            insert_cost = previous_row[col_index + 1] + 1
            delete_cost = current_row[col_index] + 1
            replace_cost = previous_row[col_index] + (
                0 if left_char == right_char else 1
            )
            current_row.append(min(insert_cost, delete_cost, replace_cost))
        previous_row = current_row

    return previous_row[-1]


def _consonant_skeleton(word):
    return re.sub(r"[aeiou]", "", word.lower())


def _has_double_letter_mismatch(expected, actual):
    double_pattern = re.compile(r"(.)\1")
    for match in double_pattern.finditer(expected):
        letter = match.group(1)
        doubled = letter + letter
        single = letter
        if doubled in expected and single in actual and doubled not in actual:
            if expected.replace(doubled, single, 1) == actual:
                return True
        if single in expected and doubled in actual and doubled not in expected:
            if actual.replace(doubled, single, 1) == expected:
                return True
    return False


def _is_prefix_suffix_error(expected, actual):
    if expected.startswith(actual) and len(expected) - len(actual) <= 4:
        suffix = expected[len(actual):]
        if suffix in COMMON_SUFFIXES or len(suffix) <= 3:
            return True

    if actual.startswith(expected) and len(actual) - len(expected) <= 4:
        suffix = actual[len(expected):]
        if suffix in COMMON_SUFFIXES or len(suffix) <= 3:
            return True

    for prefix in COMMON_PREFIXES:
        if expected.startswith(prefix) and not actual.startswith(prefix):
            if expected[len(prefix):] == actual or actual.endswith(expected[len(prefix):]):
                return True

    return False


def classify_error(expected, actual):
    expected_norm = normalize_spelling(expected)
    actual_norm = normalize_spelling(actual)

    if not actual_norm:
        return "unknown"

    if expected_norm == actual_norm:
        return "unknown"

    if " " in expected_norm or " " in actual_norm:
        return "word_boundary"

    if len(expected_norm) == len(actual_norm):
        for index in range(len(expected_norm) - 1):
            candidate = list(actual_norm)
            candidate[index], candidate[index + 1] = (
                candidate[index + 1],
                candidate[index],
            )
            if "".join(candidate) == expected_norm:
                return "transposition"

    distance = _levenshtein(expected_norm, actual_norm)

    if distance == 1 and len(actual_norm) == len(expected_norm) - 1:
        if expected_norm in SILENT_LETTER_WORDS:
            return "silent_letter"
        return "letter_omission"

    if distance == 1 and len(actual_norm) == len(expected_norm) + 1:
        return "letter_addition"

    if _has_double_letter_mismatch(expected_norm, actual_norm):
        return "double_consonant"

    if _is_prefix_suffix_error(expected_norm, actual_norm):
        return "prefix_suffix"

    if (
        len(expected_norm) == len(actual_norm)
        and _consonant_skeleton(expected_norm) == _consonant_skeleton(actual_norm)
    ):
        return "vowel_error"

    similarity = SequenceMatcher(None, expected_norm, actual_norm).ratio()
    if similarity >= 0.65:
        return "vowel_error"

    return "unknown"


def get_error_education(error_type):
    education = {
        "letter_omission": {
            "title": "Almost there",
            "emoji": "🌱",
            "message": (
                "Great effort! One letter is missing. "
                "Say the word slowly and try again."
            ),
            "tip": "Say each sound aloud and match it to a letter.",
        },
        "letter_addition": {
            "title": "So close",
            "emoji": "✏️",
            "message": (
                "Almost there! There is one extra letter. "
                "Take another careful look."
            ),
            "tip": "Check each letter one at a time from left to right.",
        },
        "transposition": {
            "title": "Nearly there",
            "emoji": "🔄",
            "message": "So close! Two letters have swapped places.",
            "tip": "Write the word once, then check each letter pair.",
        },
        "vowel_error": {
            "title": "Nice try",
            "emoji": "🔍",
            "message": "Nice try! The vowel pattern needs another look.",
            "tip": "Look for vowel teams like ea, ou, or ie.",
        },
        "double_consonant": {
            "title": "Nearly there",
            "emoji": "✨",
            "message": (
                "Nearly there! Check whether this word needs a double letter."
            ),
            "tip": "Say the word slowly and listen for a short, bumpy sound.",
        },
        "silent_letter": {
            "title": "Good attempt",
            "emoji": "👂",
            "message": (
                "Good attempt! This word contains a letter we do not clearly hear."
            ),
            "tip": "Remember which letters are silent in this word.",
        },
        "prefix_suffix": {
            "title": "You are close",
            "emoji": "🧩",
            "message": (
                "You have the main word. Check the beginning or ending."
            ),
            "tip": "Break the word into its prefix, root, and suffix.",
        },
        "word_boundary": {
            "title": "Good try",
            "emoji": "📏",
            "message": "Good try! Check where the space belongs.",
            "tip": "Say each part of the word separately, then join them.",
        },
        "unknown": {
            "title": "Keep going",
            "emoji": "💪",
            "message": (
                "You are close. Say the word slowly and try once more."
            ),
            "tip": "Use a hint if you would like a clue.",
        },
    }
    return education.get(error_type, education["unknown"])
