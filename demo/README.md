# Demo assets

Assets and notes for running the SpellCoach AI **portfolio demo**.

## Contents

| Path | Purpose |
|------|---------|
| [credentials.md](credentials.md) | Public demo login (parent only) |
| [fixtures/](fixtures/) | Sample weekly spelling PDFs |
| `../sample-data/` | Sample WeeklyList and progress JSON (reference copies) |
| `../prototype/data/` | Runtime JSON created by the seed script (gitignored) |

## Credentials (summary)

| Role | Value |
|------|--------|
| Parent email | `parent@spellcoach.demo` |
| Parent password | `spellcoach123` |
| Child access code | **N/A** — no login in current demo |

Intentionally public for reviewers. Never reuse in production. Full detail: [credentials.md](credentials.md).

## Reset demo data

From the repository root:

```bash
./scripts/seed_demo.sh
```

Or:

```bash
cd prototype
python scripts/seed_demo_data.py
```

While the app is running in Demo Mode, use the sidebar **Reset demo data** button.

Reset regenerates weekly lists, progress JSON under `prototype/data/`, and PDF fixtures under `demo/fixtures/`.

## Suggested demo path

1. Seed data and start Streamlit (`./scripts/run_prototype.sh`).
2. Parent login → dashboard (Term 1 · Week 3) or upload a fixture PDF.
3. Child path (no code) → Practice Mode → intentional misspelling → complete session.

See [../docs/demo-script.md](../docs/demo-script.md) and [../docs/demo-checklist.md](../docs/demo-checklist.md).

## Privacy

Fixture PDFs and sample progress contain **no child personal information** — only spelling words and synthetic practice stats.
