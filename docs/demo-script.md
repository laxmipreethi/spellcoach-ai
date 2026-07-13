# SpellCoach AI — Demo script

## Before the demo

```bash
pip install -r requirements.txt
python scripts/seed_demo_data.py
streamlit run app.py
```

Configure parent login in `.streamlit/secrets.toml` (not committed).

## Live flow (~8 minutes)

1. **Welcome screen** — show mascot, tagline, parent/child role cards.
2. **Parent login** — sign in with configured parent credentials.
3. **Upload a weekly PDF** — use `demo/fixtures/Term 1 - Week 1.pdf` if you want a live upload moment.
4. **Confirm extracted words** — review and save.
5. **Parent dashboard** — select **Term 1 · Week 3**.
6. **Show trend and words needing practice** — bar charts, amber chips, insight summary.
7. **Enter Child Mode** — back to welcome → I'm a Child → Week 3 → Practice Mode.
8. **Deliberate vowel error** — type `beatiful` for *beautiful* or `necesary` for *necessary*.
9. **Show classified educational feedback** — not generic errors.
10. **Correct the word** — show rotated encouragement.
11. **Complete practice** — celebration screen with mastered/keep practising chips.
12. **Return to parent dashboard** — show updated progress.
13. **Architecture note** — deterministic validation, scoring, error classification, and insights run in Python; generative AI is optional and not required for the demo.

## Reset during demo

Use **Reset demo data** in the sidebar (Demo Mode only).
