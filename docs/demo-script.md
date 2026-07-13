# Demo script

Accurate walkthrough for reviewers (~8 minutes). Paths assume the Streamlit prototype under `prototype/`.

## Before you start

```bash
# from repository root
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp prototype/.streamlit/secrets.toml.example prototype/.streamlit/secrets.toml
./scripts/seed_demo.sh
./scripts/run_prototype.sh
```

Confirm secrets match the public demo values (see [../demo/credentials.md](../demo/credentials.md)).

Chrome is recommended for text-to-speech.

---

## Live flow

### 1. Welcome

- Show mascot, tagline, and parent / child path cards.
- Note **Demo Mode** behaviour (badge / sidebar reset when enabled).

### 2. Parent login

- Choose **I'm a Parent** (or equivalent parent path).
- Sign in with:
  - Email: `parent@spellcoach.demo`
  - Password: `spellcoach123`

### 3. PDF upload (optional live moment)

- Use **Upload weekly list**.
- Pick `demo/fixtures/Term 1 - Week 1.pdf` (or Week 2–4).
- Review extracted words and save.
- If lists are already seeded, you may skip upload and go straight to the dashboard.

### 4. Parent dashboard

- Select **Term 1 · Week 3** (seeded with richer struggle patterns).
- Show metrics, session/week charts, amber “needs practice” chips, and insight summary.
- Emphasise: insights and scores are **deterministic Python**, not a live LLM.

### 5. Child path (no login)

- Log out or return to welcome.
- Choose **I'm a Child**.
- There is **no access code** in this prototype — practise starts after choosing a list.

### 6. Practice Mode — educational error

- Select Week 3 (or a list containing *beautiful* / *necessary*).
- Switch to **Practice Mode**.
- Deliberately misspell, e.g. `beatiful` for *beautiful*, or `necesary` for *necessary*.
- Show classified educational feedback (not a generic “wrong”).

### 7. Correct and complete

- Enter the correct spelling.
- Show encouragement / success feedback.
- Finish the list to reach the completion screen (score + mastered / keep practising chips).

### 8. Parent follow-up

- Return to parent dashboard and show updated progress for that week.

### 9. Architecture close

One sentence for reviewers:

> Deterministic code validates spelling, classifies errors, scores sessions, and stores progress. Educational meanings/tips in the demo are static content in `ai_service.py`. OpenAI is available as a future client dependency, not the current demo path.

---

## Reset mid-demo

Sidebar → **Reset demo data** (Demo Mode only), or re-run `./scripts/seed_demo.sh`.
