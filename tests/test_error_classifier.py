"""Tests for spelling error classification."""

from services.error_classifier import classify_error, get_error_education


def test_classify_transposition():
    assert classify_error("friend", "freind") == "transposition"


def test_classify_vowel_error():
    assert classify_error("school", "schoal") == "vowel_error"


def test_classify_letter_omission():
    assert classify_error("school", "schol") == "letter_omission"


def test_classify_letter_addition():
    assert classify_error("school", "schooll") == "letter_addition"


def test_classify_silent_letter():
    assert classify_error("through", "throuh") == "silent_letter"


def test_education_messages_are_child_friendly():
    for error_type in (
        "letter_omission",
        "letter_addition",
        "transposition",
        "vowel_error",
        "unknown",
    ):
        education = get_error_education(error_type)
        combined = f"{education['title']} {education['message']}".lower()
        assert "wrong" not in combined
        assert "failed" not in combined
        assert "bad" not in combined
        assert education["message"]
        assert education["tip"]
