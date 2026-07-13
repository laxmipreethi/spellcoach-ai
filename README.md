# SpellCoach AI

Premium spelling coach for Australian primary school students — demo-ready Streamlit prototype.

## Quick start

```bash
pip install -r requirements.txt
python scripts/seed_demo_data.py
streamlit run app.py
```

Configure parent login in `.streamlit/secrets.toml` (gitignored, never commit secrets):

```toml
DEMO_PARENT_EMAIL = "your-parent-email@example.com"
DEMO_PARENT_PASSWORD = "your-password"
```

## Demo mode

- **Demo Mode** badge shown by default
- Auto-seeds three weekly lists with realistic progress on first run
- **Reset demo data** button in the sidebar restores the demo state
- Disable with `SPELLCOACH_DEMO_MODE=false`

## Demo assets

| Asset | Path |
|-------|------|
| PDF fixtures | `demo/fixtures/Term 1 - Week 1.pdf` (and Week 2, 3) |
| Demo script | `docs/demo-script.md` |
| 5-min checklist | `docs/demo-checklist.md` |
| Architecture | `docs/architecture.md` |

## Tests

```bash
pytest tests/
```

## Stack

Python · Streamlit · Altair · pypdf · local JSON storage

Architecture: `app.py` orchestrates · business logic in `services/` · UI in `UI/`
