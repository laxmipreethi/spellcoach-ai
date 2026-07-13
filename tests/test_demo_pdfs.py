"""Tests for PDF extraction against demo fixtures."""

from pathlib import Path

import pytest

from services.pdf_service import (
    PdfValidationError,
    build_weekly_list_draft,
    parse_pdf_filename,
)

FIXTURES_DIR = Path(__file__).resolve().parent.parent / "demo" / "fixtures"


@pytest.mark.parametrize(
    "filename",
    [
        "Term 1 - Week 1.pdf",
        "Term 1 - Week 2.pdf",
        "Term 1 - Week 3.pdf",
    ],
)
def test_demo_fixture_pdfs_extract(filename):
    pdf_path = FIXTURES_DIR / filename
    if not pdf_path.exists():
        pytest.skip("Run python scripts/seed_demo_data.py first")

    file_bytes = pdf_path.read_bytes()
    validate_name = parse_pdf_filename(filename)
    assert validate_name[0] == "Term 1"

    draft = build_weekly_list_draft(filename, file_bytes)
    assert len(draft.words) == 10
    assert draft.term_details == "Term 1"


def test_invalid_pdf_name_raises():
    with pytest.raises(PdfValidationError):
        parse_pdf_filename("Week 1.pdf")
