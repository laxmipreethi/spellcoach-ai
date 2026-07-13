import pytest

from models.word_progress import WordProgress
from services.pdf_service import (
    PdfValidationError,
    extract_spelling_words,
    parse_pdf_filename,
    validate_pdf_upload,
)
from services.progress_analytics import (
    get_mastered_words,
    get_struggled_words,
    get_weekly_score,
    is_struggled_word,
)


def test_parse_pdf_filename_valid():
    term, week = parse_pdf_filename("Term 1 - Week 3.pdf")
    assert term == "Term 1"
    assert week == "Week 3"


def test_parse_pdf_filename_invalid():
    with pytest.raises(PdfValidationError):
        parse_pdf_filename("Week 3.pdf")


def test_validate_pdf_upload_rejects_non_pdf():
    with pytest.raises(PdfValidationError):
        validate_pdf_upload("Term 1 - Week 3.txt", b"hello")


def test_validate_pdf_upload_rejects_invalid_pdf_bytes():
    with pytest.raises(PdfValidationError):
        validate_pdf_upload("Term 1 - Week 3.pdf", b"not-a-pdf")


def test_extract_spelling_words_from_lines():
    text = "1. because\n2. beautiful\nfriend\n"
    words = extract_spelling_words(text)
    assert words == ["because", "beautiful", "friend"]


def test_mastered_word_rules():
    session_word_results = {
        "because": WordProgress(
            word="because",
            attempts=1,
            hints_used=0,
            answered_correctly=True,
            first_correct_attempt=1,
        )
    }

    class Session:
        word_results = session_word_results

    assert get_mastered_words(Session()) == ["because"]


def test_struggled_word_rules():
    struggled = WordProgress(
        word="friend",
        attempts=3,
        hints_used=1,
        answered_correctly=True,
        first_correct_attempt=3,
    )
    never_correct = WordProgress(
        word="school",
        attempts=2,
        hints_used=0,
        answered_correctly=False,
        first_correct_attempt=None,
    )

    assert is_struggled_word(struggled)
    assert is_struggled_word(never_correct)

    class Session:
        word_results = {
            "friend": struggled,
            "school": never_correct,
        }

    assert set(get_struggled_words(Session())) == {"friend", "school"}


def test_weekly_score_counts_correct_words():
    class Session:
        word_results = {
            "a": WordProgress(
                word="a",
                attempts=1,
                answered_correctly=True,
                first_correct_attempt=1,
            ),
            "b": WordProgress(
                word="b",
                attempts=2,
                answered_correctly=False,
            ),
        }

    assert get_weekly_score(Session(), 2) == 1
