"""PDF upload validation and spelling-word extraction."""

import re
from io import BytesIO

from models.weekly_list import WeeklyList

MAX_PDF_SIZE_BYTES = 2 * 1024 * 1024
FILENAME_PATTERN = re.compile(r"^(.+) - (.+)\.pdf$", re.IGNORECASE)
WORD_PATTERN = re.compile(r"^[A-Za-z][A-Za-z\s\-']{0,39}$")
BULLET_PREFIX = re.compile(r"^[\d]+[\.\)]\s*|^[-•*]\s*")


class PdfValidationError(ValueError):
    pass


def parse_pdf_filename(filename):
    match = FILENAME_PATTERN.match(filename.strip())
    if not match:
        raise PdfValidationError(
            "Name your file like: Term 1 - Week 3.pdf"
        )

    term_details = match.group(1).strip()
    week_details = match.group(2).strip()

    if not term_details or not week_details:
        raise PdfValidationError(
            "Term and week details must not be empty."
        )

    if len(term_details) > 100 or len(week_details) > 100:
        raise PdfValidationError(
            "Term or week details are too long."
        )

    return term_details, week_details


def validate_pdf_upload(filename, file_bytes):
    if not filename.lower().endswith(".pdf"):
        raise PdfValidationError("Please upload a PDF file.")

    if not file_bytes:
        raise PdfValidationError("The uploaded file is empty.")

    if len(file_bytes) > MAX_PDF_SIZE_BYTES:
        raise PdfValidationError(
            "This file is too big. Maximum size is 2 MB."
        )

    if not file_bytes.startswith(b"%PDF"):
        raise PdfValidationError("This file does not look like a valid PDF.")

    parse_pdf_filename(filename)


def extract_text_from_pdf(file_bytes):
    try:
        from pypdf import PdfReader
    except ImportError as error:
        raise PdfValidationError(
            "PDF support is not installed."
        ) from error

    reader = PdfReader(BytesIO(file_bytes))
    pages_text = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            pages_text.append(page_text)

    return "\n".join(pages_text)


SKIP_LINE_PREFIXES = (
    "weekly spelling list",
    "spelling words",
    "term ",
    "oakwood primary",
    "practise these words",
)


def extract_spelling_words(pdf_text):
    words = []
    seen = set()

    for raw_line in pdf_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        lowered = line.lower()
        if any(lowered.startswith(prefix) for prefix in SKIP_LINE_PREFIXES):
            continue

        line = BULLET_PREFIX.sub("", line).strip()
        if not line:
            continue

        if line.isdigit():
            continue

        if len(line) > 40:
            continue

        if not WORD_PATTERN.match(line):
            continue

        normalized = line.lower()
        if normalized in seen:
            continue

        seen.add(normalized)
        words.append(line)

    return words


def build_weekly_list_draft(filename, file_bytes):
    validate_pdf_upload(filename, file_bytes)
    term_details, week_details = parse_pdf_filename(filename)
    pdf_text = extract_text_from_pdf(file_bytes)
    words = extract_spelling_words(pdf_text)

    if not words:
        raise PdfValidationError(
            "We couldn't find spelling words in this PDF."
        )

    if len(words) > 50:
        raise PdfValidationError(
            "Too many words were found. Please check the PDF."
        )

    return WeeklyList(
        term_details=term_details,
        week_details=week_details,
        words=words,
    )
