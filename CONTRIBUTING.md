# Contributing to SpellCoach AI

Thanks for your interest in improving this prototype. Please keep contributions accurate to the project’s scope: it is a **demo / prototype**, not a production SaaS codebase.

## Code of Conduct

Participate under the [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Architecture expectations

- `prototype/app.py` — orchestrator only
- Business logic → `prototype/services/`
- UI → `prototype/UI/`
- Domain objects → `prototype/models/` (prefer **WeeklyList** over ad-hoc JSON in the UI)
- Do not invent features in docs; classify as Implemented / Demo / Planned honestly

## Setup

```bash
git clone https://github.com/laxmipreethi/spellcoach-ai.git
cd spellcoach-ai
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp prototype/.streamlit/secrets.toml.example prototype/.streamlit/secrets.toml
./scripts/seed_demo.sh
./scripts/run_prototype.sh
```

## Branches

- `main` — stable demo
- Feature branches: `feat/...`, `fix/...`, `docs/...`

Open a pull request against `main`. Do not force-push shared branches.

## Commit style

Prefer short, imperative subjects focused on **why**:

- `fix vowel error feedback for silent-letter edge cases`
- `docs: clarify static ai_service demo path`

Avoid committing secrets, real child data, or private school PDFs.

## Testing

```bash
cd prototype
pytest tests/
```

Add or update tests when changing classifiers, PDF parsing, analytics, or seed behaviour.

## Pull requests

Please include:

1. What changed and why
2. Feature status if user-facing (Implemented / Demo / Planned)
3. How you tested
4. Screenshots for UI changes (optional but helpful)

## Documentation

Australian English in product-facing copy where the app already uses it (`practise`, etc.). Keep README and docs free of exaggerated AI claims.

## Security

See [SECURITY.md](SECURITY.md). Never open issues that include real secrets; use private disclosure.
