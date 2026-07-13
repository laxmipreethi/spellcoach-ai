# DEMO credentials

> **DEMO ONLY** — Intentionally public for portfolio reviewers.  
> **Never reuse these values in a production system.**  
> Do not treat this file as a production secrets store.

## Parent login (Implemented)

Configured via `prototype/.streamlit/secrets.toml` (copy from `secrets.toml.example`):

| Field | DEMO value |
|-------|------------|
| Email / username | `parent@spellcoach.demo` |
| Password | `spellcoach123` |

## Child access (Implemented vs Planned)

| Field | Current demo | Status |
|-------|--------------|--------|
| Access code / PIN | **N/A** — children enter without login | **Implemented:** no child login |
| Optional child PIN | — | **Planned** (not available in this prototype) |

There is no child username, password, or access code to enter in v1.0-demo.

## Related configuration

- Demo Mode: `SPELLCOACH_DEMO_MODE` (default on) — see `.env.example`
- OpenAI API key: **not required** for the demo (static content in `ai_service.py`)
