# SpellCoach AI — Live Demo Script

**Duration:** ~8 minutes  
**Audience:** Senior AI engineers and product leaders

## Before you start

```bash
pip install -r requirements.txt
streamlit run app.py
```

**Parent login:** `parent@spellcoach.demo` / `spellcoach123`  
**Sample PDFs:** `demo/sample_pdfs/Term 1 - Week 4.pdf`

---

## 1. Welcome (30 sec)

Open the app. Point out:

- Warm, centred design — feels like a real children's product, not a prototype
- Clear parent vs child entry
- Friendly mascot and brand

**Action:** Tap **I'm a Child** briefly to show child routing, then go back.

---

## 2. Parent dashboard (2 min)

**Action:** **I'm a Parent** → sign in.

Highlight:

- Gradient hero header and metric cards
- Pre-loaded **Term 1 · Week 3** progress (4/5 score, trend over 3 sessions)
- AI-style weekly narrative summarising mastered vs focus words
- Mastered words vs words to practise again

**Optional live moment:** Upload `demo/sample_pdfs/Term 1 - Week 4.pdf`, review extracted words, save.

---

## 3. Child learning mode (1.5 min)

**Action:** Back to welcome → **I'm a Child** → select **Term 1 · Week 3**.

Switch to **Learning Mode**.

Highlight:

- Word grid with playful pills
- Rich meanings, example sentences, and memory tricks
- **Hear this word** (browser text-to-speech)

Pick **remember** or **surprise** — words flagged on the parent dashboard.

---

## 4. Child practice mode — the hero moment (3 min)

Switch to **Practice Mode**.

**Intentional wrong spellings to demo error classification:**

| Word | Type this | Error shown |
|------|-----------|-------------|
| surprise | `surpise` | Missing letter |
| remember | `rember` | Missing letter |
| different | `diferent` | Vowel detective |

Highlight:

- Educational feedback — not generic "wrong"
- Progressive hints (letter count → first/last → memory clue)
- Positive encouragement on every interaction
- Must spell correctly to unlock **Next word**
- Celebration screen with confetti on completion

---

## 5. Architecture talking points (1 min)

If asked about production readiness:

- **Deterministic engine:** validation, scoring, error classification, hints L1–2 — all Python, no AI required
- **Generative layer (future):** meanings, hints L3, parent narratives — schema-validated with static fallbacks
- **Separation of concerns:** services / models / UI — maps directly to FastAPI + Next.js migration plan
- **No child PII** in progress data

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Login fails | Check `.streamlit/secrets.toml` |
| No speech | Use Chrome; allow audio |
| Empty child lists | Parent must have saved lists in `data/` |
| PDF upload fails | Filename must match `Term 1 - Week 4.pdf` format |

---

## Suggested demo flow (one path)

Welcome → Parent login → Week 3 dashboard → Logout → Child → Week 3 Practice → intentional errors → hints → finish → Parent dashboard shows updated progress
