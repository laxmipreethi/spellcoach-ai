"""Generate realistic sample spelling-list PDFs for live demos."""

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

OUTPUT_DIR = Path(__file__).resolve().parent.parent.parent / "demo" / "fixtures"

SAMPLE_LISTS = {
    "Term 1 - Week 4.pdf": [
        "adventure",
        "enormous",
        "favourite",
        "knowledge",
        "question",
    ],
    "Term 1 - Week 2.pdf": [
        "because",
        "friend",
        "school",
        "people",
        "beautiful",
    ],
    "Term 1 - Week 3.pdf": [
        "different",
        "important",
        "remember",
        "sentence",
        "surprise",
    ],
}


def build_pdf(filename, words):
    term_week = filename.replace(".pdf", "")
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, "Weekly Spelling List", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", size=13)
    pdf.cell(0, 10, term_week, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(6)
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(
        0,
        6,
        "Practise these words every day. Ask a grown-up to test you!",
    )
    pdf.ln(8)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Spelling words:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", size=12)
    for index, word in enumerate(words, start=1):
        pdf.cell(0, 8, f"{index}. {word}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 9)
    pdf.multi_cell(
        0,
        5,
        "Oakwood Primary School · Year 3 · Mrs Patterson",
    )
    return pdf.output()


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for filename, words in SAMPLE_LISTS.items():
        output_path = OUTPUT_DIR / filename
        pdf_bytes = build_pdf(filename, words)
        output_path.write_bytes(pdf_bytes)
        print(f"Created {output_path}")


if __name__ == "__main__":
    main()
