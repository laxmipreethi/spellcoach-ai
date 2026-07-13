# Known limitations

Honest limits of SpellCoach AI **v1.0-demo**. This is a prototype, not a production learning platform.

## Product and access

- Single demo parent account via Streamlit secrets — not multi-user auth.
- Children enter **without login**; no PIN or access code (optional child PIN is planned only).
- Anyone with the running app can open Child Mode.
- No school roster, teacher accounts, or classroom management.

## Data and privacy

- Progress and lists stored as **local JSON** under `prototype/data/` — no cloud sync, backups, or multi-device access.
- Not designed to hold real child personal information; do not load real student identities into this demo.
- No encryption at rest beyond whatever the host filesystem provides.

## AI and content

- Meanings, tips, hints, and encouragement are **static** dictionaries/templates in `ai_service.py`.
- Live OpenAI is **not** on the demo path (package may be installed for future use only).
- Unknown words fall back to generic templates — coverage is incomplete for arbitrary lists.
- Parent “insights” are rule/template based, not generative analysis of writing samples.

## Spelling and feedback

- Error classification is heuristic; some attempts map to `unknown`.
- Hint level 3 does not call a model today; it returns static clue text.
- Mastery / “needs practice” heuristics are demo-oriented, not researched adaptive learning.

## PDF pipeline

- Requires filenames like `Term 1 - Week 3.pdf`.
- Extraction works best on simple text PDFs; complex layouts, scans, and image-only PDFs may fail.
- 2 MB size limit; no virus scanning or quarantine workflow.
- Not a full OCR product.

## Platform (Streamlit)

- Session state is process-local; refresh/multi-tab behaviour can surprise users.
- UI polish and mobile layout are constrained by Streamlit.
- Browser TTS depends on the client (Chrome recommended); not a cloud speech service.
- Not horizontally scalable as a multi-tenant SaaS.

## Testing and ops

- CI runs pytest (and a syntax check); no full end-to-end browser suite in CI.
- No production monitoring, rate limiting, or SLA.

## Intentional non-goals (for now)

- Payments, subscriptions, or app-store distribution.
- Curriculum accreditation or official NAPLAN tooling.
- Claiming production-grade child safety compliance beyond “prototype / no real PII.”

For roadmap context see [roadmap.md](roadmap.md). For design rationale see [design-decisions.md](design-decisions.md).
