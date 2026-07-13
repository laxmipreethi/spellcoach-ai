# Prototype — Streamlit app

This folder contains the **Streamlit prototype** for SpellCoach AI: rapid experimentation, local demos, and portfolio review.

It is **not** the planned production application.

## Why it exists

Streamlit made it possible to validate product flow, domain models, and deterministic teaching logic quickly. The prototype is preserved for:

- reproducible demos
- learning and comparison
- a clear services/models boundary that can migrate later

## Production direction

Long-term architecture is expected to move toward:

| Layer | Planned stack |
|-------|----------------|
| UI | Next.js |
| API / business logic | FastAPI (porting `services/`) |
| Auth, DB, storage | Supabase |

Until then, run everything from this folder.

## Layout

```text
prototype/
├── app.py              # Orchestrator only
├── UI/                 # Streamlit views
├── services/           # Business logic
├── models/             # WeeklyList, progress models
├── data/               # Local JSON (generated / seeded)
├── scripts/            # seed_demo_data.py, generate_demo_pdfs.py
├── tests/              # pytest
├── assets/             # Mascot and static assets
└── .streamlit/         # config + secrets example
```

## Run from this folder

```bash
# from repository root
python3 -m venv .venv
source .venv/bin/activate
pip install -r prototype/requirements.txt

cp prototype/.streamlit/secrets.toml.example prototype/.streamlit/secrets.toml

cd prototype
python scripts/seed_demo_data.py
streamlit run app.py
```

Or from the repo root:

```bash
./scripts/seed_demo.sh
./scripts/run_prototype.sh
```

## Demo credentials

| Role | Value |
|------|--------|
| Parent email | `parent@spellcoach.demo` |
| Parent password | `spellcoach123` |
| Child | No login / no access code in this prototype |

See [`../demo/credentials.md`](../demo/credentials.md).

## Tests

```bash
cd prototype
pytest tests/
```

## AI note

`services/ai_service.py` serves **deterministic static** meanings, tips, hints, and encouragement. The `openai` package may appear in `requirements.txt` for future use; **live OpenAI is not the current demo path**.
