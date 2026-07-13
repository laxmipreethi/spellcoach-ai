# Roadmap

Status labels: **done** · **demo** · **planned**

## Version 0.1 — Core loop

**Status: done (historical)**

- WeeklyList domain model
- Learning Mode and Practice Mode shells
- Local JSON storage for lists
- Basic Streamlit orchestration (`app.py`)

## Version 0.2 — Teaching logic

**Status: done (historical)**

- Deterministic error classification and educational feedback
- Progressive hints (levels 1–3)
- Progress models and parent-facing analytics foundations
- PDF upload validation and word extraction

## Version 1.0 — Demo / Prototype (current)

**Status: demo**

- Demo mode with seed / reset
- Demo PDF fixtures and sample JSON
- Parent demo login (public credentials)
- Child entry **without** access code
- Parent dashboard charts and insight summaries
- Static educational content via `ai_service.py`
- pytest suite and GitHub Actions CI
- Portfolio-oriented documentation

## Production

**Status: planned**

- Next.js UI + FastAPI services + Supabase (auth, Postgres, storage)
- Real parent accounts; optional **child PIN**
- Proper secrets management (no public passwords)
- Hardened PDF ingest and quotas
- Hosting, monitoring, and privacy review suitable for real families
- Migrate services with minimal rewrite of deterministic rules

## Future AI

**Status: planned**

- Optional live, schema-validated generation for meanings / tips / summaries
- Retain static fallbacks when the model is unavailable
- Evaluation for hint quality and answer leakage
- Adaptive practice and spaced repetition (product layer on top of WeeklyList)
- Richer cross-term analytics — still driven by stored progress, not free-form LLM scoring

Nothing in **Production** or **Future AI** is claimed as implemented in this repository.
