# Five-minute demo checklist

- [ ] `pip install -r requirements.txt` completed
- [ ] `prototype/.streamlit/secrets.toml` present (from example)
- [ ] `./scripts/seed_demo.sh` completed
- [ ] `./scripts/run_prototype.sh` (or `cd prototype && streamlit run app.py`) running
- [ ] Parent login works (`parent@spellcoach.demo` / `spellcoach123`)
- [ ] Welcome screen: parent and child paths visible
- [ ] Child path: **no** access code required
- [ ] Parent dashboard loads; charts and word chips render
- [ ] Practice: misspell a word → educational error feedback
- [ ] Practice: correct spelling → success feedback
- [ ] Completion screen shows score / chips
- [ ] Demo Mode reset button works (or seed script restores data)
- [ ] Optional: PDF upload with `demo/fixtures/Term 1 - Week 3.pdf`
- [ ] Chrome recommended for speech
- [ ] `cd prototype && pytest tests/` passes

## Quick paths

| Goal | Action |
|------|--------|
| Parent metrics | Login → Term 1 · Week 3 |
| Error feedback | Child → Week 3 → Practice → misspell |
| Live upload | Parent → Upload → fixture PDF |

## If something breaks

| Issue | Fix |
|-------|-----|
| Empty lists | `./scripts/seed_demo.sh` or Reset demo data |
| Login fails | Copy `secrets.toml.example` → `secrets.toml` |
| Missing PDFs | Re-run seed (regenerates fixtures) |
| No speech | Use Chrome; check volume |
