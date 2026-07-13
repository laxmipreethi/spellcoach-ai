# Demo PDF fixtures

Sample weekly spelling-list PDFs for parent upload demos and automated tests.

## Files

| File | Contents |
|------|----------|
| `Term 1 - Week 1.pdf` | Week 1 spelling words (simpler / everyday list) |
| `Term 1 - Week 2.pdf` | Week 2 words (includes common silent-letter patterns) |
| `Term 1 - Week 3.pdf` | Week 3 words (longer / trickier list — good for dashboard demos) |
| `Term 1 - Week 4.pdf` | Week 4 words (extra fixture for upload testing) |

Filenames follow the exact pattern required by `pdf_service`:

```text
{Term details} - {Week details}.pdf
```

Example: `Term 1 - Week 3.pdf`

## Regenerate fixtures

From the repository root:

```bash
./scripts/seed_demo.sh
```

Or from `prototype/`:

```bash
python scripts/seed_demo_data.py
```

Seeding refreshes runtime JSON under `prototype/data/` and regenerates PDFs in this folder.

## Upload test

1. `cd prototype && streamlit run app.py` (or `./scripts/run_prototype.sh`)
2. Sign in as the demo parent
3. **Upload weekly list** → choose a PDF from this folder
4. Review extracted words and save

No child personal information is included in these files.
