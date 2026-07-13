# AI system design

How SpellCoach AI uses (and does not use) AI in the current prototype, and what is planned next.

## Principle

**AI advises. Deterministic code decides.**

| Deterministic (always local) | Advisory / language (demo: static) |
|------------------------------|-------------------------------------|
| Spelling validation | Word meanings |
| Error classification | Memory tips |
| Hint levels 1–2 (letter count, first/last) | Hint level 3 (memory clue text) |
| Scoring and session completion | Encouragement / completion messages |
| Progress persistence | Parent weekly narrative text |
| Parent login check | — |

An LLM must never be the sole authority for “correct” vs “incorrect.”

---

## Current AI usage (v1.0-demo)

### What runs today

Educational language comes from **`prototype/services/ai_service.py`**:

- Curated dictionaries: meanings, example sentences, memory tips, hints
- Rotating encouragement and completion strings
- Template-based parent weekly narrative (`get_parent_weekly_narrative`)

Call sites include Learning Mode, Practice Mode hints (level 3), and related UI feedback paths.

### What does **not** run today

- No `openai` client calls in application code
- No streaming chat tutor
- No embedding search or RAG over curriculum
- No live “generate a hint from the model” path in the demo

The **OpenAI Python package** may be listed in `prototype/requirements.txt` so a future client can be added without restructuring dependencies. For reviewers: **OpenAI client available for future use; demo uses deterministic static educational content.**

---

## Future AI usage (planned)

When live generation is introduced, intended roles are:

| Capability | Approach |
|------------|----------|
| Meanings / example sentences | Schema-validated model output + cache |
| Richer level-3 hints | Model optional; fall back to static hint |
| Parent summaries | Model optional; fall back to template narrative |
| Encouragement variety | Model optional; keep safe allowlisted tone |

Still out of scope for “AI decides”: scoring, mastery rules, auth, and persistence.

---

## Prompt engineering (future)

Planned constraints when prompts are added:

1. **Fixed JSON schema** — e.g. `{ "meaning": str, "tip": str }` with max lengths.
2. **Age-appropriate tone** — primary-school friendly; no shame language.
3. **Australian English** where relevant (`practise`, `favourite`, etc.).
4. **No answer leakage** — hints must not spell the full target word when the child is still attempting it (level-3 text should remain a clue, not the solution).
5. **Grounding** — pass only the target word and allowed metadata; do not send unnecessary child identifiers.

Prompts are not shipped as a live path in this demo; document them here for design continuity.

---

## Fallback behaviour

Current behaviour is already “fallback-first”:

```text
lookup(word) → dictionary hit
            → else generic template for that content type
```

Future live path should preserve the same contract:

```text
try schema-validated model response
  → on success: use response
  → on timeout / error / invalid schema: use static dictionary / template
```

The UI should not fail closed when generation is unavailable.

---

## Deterministic validation

Practice Mode compares normalised child input to the expected word in Python. Incorrect attempts go through `error_classifier` → `feedback_service` for educational messaging. Progressive hints:

| Level | Source |
|-------|--------|
| 1 | Deterministic letter count |
| 2 | Deterministic first/last (+ vowel mention) |
| 3 | `ai_service.get_hint` (static dictionary today) |

Parent insights (`parent_insight_service`, `progress_analytics`) aggregate stored progress with rules and templates — not a live model.

---

## Limitations (AI-specific)

- Static coverage is incomplete for arbitrary word lists; unknown words get generic templates.
- Error-type education is rule-based; some mis-spellings map to `unknown`.
- “AI” in the product name describes the product vision and advisory layer — **not** a claim that every string is model-generated in this demo.
- No evaluation harness yet for live LLM quality, toxicity, or hint leakage.

See also [limitations.md](limitations.md) and [design-decisions.md](design-decisions.md).
