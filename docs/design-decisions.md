# Design decisions

Engineering judgement behind SpellCoach AI (prototype). This document explains **why**, not only **what**.

## Context

SpellCoach AI is a time-boxed **demo / prototype**. Goals were:

1. Prove a coherent product loop (parent upload → child practise → parent insight).
2. Keep architecture clean enough to discuss in interviews and to migrate later.
3. Prefer honest, deterministic teaching logic over claiming a “fully AI” product.

Trade-offs favour speed of experimentation and demo reliability over production hardening.

---

## Why Streamlit for the prototype

**Decision:** Build the first UI in Streamlit.

**Why:**

- Fast path from Python services to a clickable demo.
- No separate frontend build pipeline for early validation.
- Good enough for parent/child flows and charts (Altair).

**Trade-off:** Streamlit session state, layout limits, and single-process hosting are poor fits for multi-user production. That is accepted for the prototype.

**Production change:** Next.js (or similar) for routes, accessibility, and branded UX; keep business rules in a Python API.

---

## Why rapid prototyping over UI perfection

**Decision:** Ship a clear, friendly UI without a design-system overhaul.

**Why:** Product and architecture risk mattered more than pixel polish. Reviewers should experience Learning Mode, Practice Mode, error feedback, and the dashboard — not a marketing site.

**Trade-off:** Visual consistency and mobile polish remain limited.

---

## Why deterministic code owns scoring and validation

**Decision:** Spelling checks, scores, mastery heuristics, progress writes, and auth checks are pure Python.

**Why:**

- Children must not get random “correct” or “incorrect” from an LLM.
- Progress must be reproducible for demos and tests.
- Error classification can be unit-tested (`error_classifier`).

**Principle:** *AI advises. Deterministic code decides.*

---

## Why “AI” content is static in the demo

**Decision:** `ai_service.py` uses curated dictionaries and templates for meanings, example sentences, memory tips, hints, encouragement, and parent narrative text.

**Why:**

- Demo works offline without an API key.
- Content is predictable for reviewers.
- Avoids exaggerating live LLM capabilities.

The `openai` package is listed for **future** client work. It is **not** invoked on the current demo path.

**Production change:** Optional schema-validated model calls for language generation only, with the same static fallbacks when the API fails or is unset.

---

## Why services and models are separated

**Decision:** `app.py` orchestrates; `UI/` renders; `services/` holds logic; `models/` hold WeeklyList and progress structures.

**Why:**

- Matches Separation of Concerns.
- UI stays free of scoring and PDF rules.
- Services can move to FastAPI with minimal rewrite.

---

## Why storage is abstracted

**Decision:** `storage_service` / `progress_service` read and write JSON behind small APIs.

**Why:** Callers depend on WeeklyList / WeeklyProgress, not file paths scattered through the UI. Swapping JSON for Postgres later should not rewrite Practice Mode.

**Trade-off:** No migrations, concurrency control, or multi-device sync in the prototype.

---

## Why parent login exists but children have none

**Decision:** Parents authenticate with demo secrets; children enter from the welcome screen with **no access code**.

**Why:** Parents need a gated area for uploads and insights. Child login adds friction for a classroom-style demo. Optional child PIN is **planned**, not implemented.

**Trade-off:** Anyone with the running app can open Child Mode. Acceptable only because this is a local/demo prototype with no real child PII.

---

## Why PDF upload uses strict filenames

**Decision:** Require names like `Term 1 - Week 3.pdf` and validate size/type before extraction.

**Why:** Term/week metadata must be reliable without OCR or complex layout parsing. Keeps demos and fixtures predictable.

**Trade-off:** Arbitrary school PDF layouts may fail; extraction is best-effort for simple text PDFs.

---

## Why migrate later to Next.js + FastAPI + Supabase

| Concern | Streamlit prototype | Planned production |
|---------|---------------------|--------------------|
| Auth | Single demo parent in secrets | Proper accounts (e.g. Supabase Auth) |
| Data | Local JSON | Postgres + storage |
| UI | One process, limited routing | Next.js app structure |
| API | In-process services | FastAPI HTTP boundary |
| Scale / ops | Laptop demo | Hosted, monitored |

Services already encode most domain rules; the migration is primarily packaging and infrastructure, not a full rewrite of teaching logic.

---

## Trade-offs accepted for demo deadlines

- No multi-tenant isolation.
- No real payment, school roster, or curriculum alignment engine.
- No live LLM cost/latency handling.
- Limited internationalisation (Australian English spelling in product copy).
- Screenshots and polish left as follow-up assets.

These are conscious scope cuts, not accidental omissions.

---

## What would change in production

1. Replace demo secrets with real auth; add optional child PIN.
2. Persist WeeklyList / progress in a database; never store child PII lightly.
3. Keep deterministic validation; add optional LLM generation with schema checks and fallbacks.
4. Harden PDF pipeline (layout edge cases, virus scanning, quotas).
5. Move UI to Next.js; expose services via FastAPI.
6. Add observability, rate limits, and a proper security review.

Until then, treat this repository as an architectural and product prototype — accurate, runnable, and honest about its limits.
