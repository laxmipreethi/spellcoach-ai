# Demo PDF fixtures

Use these files to test parent PDF upload during demos or development.

## Files

- `Term 1 - Week 1.pdf`
- `Term 1 - Week 2.pdf`
- `Term 1 - Week 3.pdf`

Each PDF contains the spelling words for that week and uses the exact filename format expected by SpellCoach AI.

## Regenerate fixtures

```bash
python scripts/seed_demo_data.py
```

This reseeds weekly lists, progress data, and regenerates all PDF fixtures.

## Upload test

1. Run `streamlit run app.py`
2. Sign in as a parent
3. Click **Upload weekly list**
4. Choose a PDF from this folder
5. Review extracted words and save

No child personal information is included in these files.
