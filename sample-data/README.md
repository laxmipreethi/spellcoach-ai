# Sample data

Reference JSON for SpellCoach AI domain objects. Useful for tests, docs, and understanding shapes without running the app.

Runtime demo data used by Streamlit lives in `prototype/data/` (created by the seed script and gitignored). Prefer re-seeding over editing gitignored runtime files by hand.

## Layout

```text
sample-data/
├── weekly-lists/
│   ├── Term_1_Week_1.json
│   ├── Term_1_Week_2.json
│   └── Term_1_Week_3.json
├── progress/
│   ├── Term_1_Week_1.json
│   ├── Term_1_Week_2.json
│   └── Term_1_Week_3.json
└── words.csv                 # legacy / simple word dump — prefer WeeklyList JSON
```

## WeeklyList

Each weekly-list file mirrors the `WeeklyList` model:

- `term_details` — e.g. `"Term 1"`
- `week_details` — e.g. `"Week 1"`
- `words` — ordered list of spelling strings

## Progress

Progress files store practice sessions and per-word attempt stats consistent with `WeeklyProgress` / `WordProgress`. They are synthetic demo statistics, not real student records.

## Usage notes

- Application code should load **WeeklyList** via services, not parse these files from the UI.
- To refresh the live demo, run `./scripts/seed_demo.sh` (writes `prototype/data/` and `demo/fixtures/`).
- Do not commit real child names or school identifiers into this folder.
