# SpellCoach AI — Five-minute demo checklist

- [ ] `python scripts/seed_demo_data.py` completed
- [ ] `streamlit run app.py` running without errors
- [ ] Parent login works (secrets configured locally)
- [ ] Welcome screen: no sidebar, role cards visible
- [ ] Parent dashboard: no raw `</div>` text
- [ ] Word chips show separately (not concatenated)
- [ ] Progress charts render (sessions + weeks)
- [ ] Child practice: educational error on vowel mistake
- [ ] Child practice: completion screen shows score + chips
- [ ] Demo Mode badge visible
- [ ] Reset demo data button works
- [ ] PDF upload tested with `demo/fixtures/Term 1 - Week 3.pdf`
- [ ] Browser: Chrome recommended for text-to-speech
- [ ] `pytest tests/` passes

## Quick paths

| Goal | Action |
|------|--------|
| Parent metrics | Login → Week 3 dashboard |
| Error feedback | Child → Week 3 → Practice → misspell a word |
| Live upload | Parent → Upload weekly list → pick fixture PDF |

## If something breaks

| Issue | Fix |
|-------|-----|
| Empty lists | Run seed script or click Reset demo data |
| Login fails | Check `.streamlit/secrets.toml` |
| Missing PDFs | `python scripts/seed_demo_data.py` |
| No speech | Use Chrome; check volume |
