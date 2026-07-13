# Architecture

SpellCoach AI (prototype) is a Streamlit application under `prototype/` with clear layers: UI, services, models, and local storage.

## High-level

```mermaid
flowchart LR
    User[Parent or child]
    UI[Streamlit UI]
    Svc[Services]
    Mod[Models]
    Store[JSON files]

    User --> UI
    UI --> Svc
    Svc --> Mod
    Svc --> Store
```

`app.py` is an **orchestrator only**. It chooses views and wires session state. Business rules live in `services/`. Presentation lives in `UI/`. Domain objects live in `models/`.

## Layer diagram

```mermaid
flowchart TB
    subgraph ui [UI — prototype/UI]
        welcome[auth_view]
        dash[parent_dashboard]
        pdfui[pdf_upload]
        learn[learning_mode]
        practise[practice_mode]
    end

    subgraph svc [Services — prototype/services]
        authlogic[Demo login via secrets]
        pdf[pdf_service]
        storage[storage_service]
        progress[progress_service]
        analytics[progress_analytics]
        insight[parent_insight_service]
        errors[error_classifier]
        feedback[feedback_service]
        hints[hint_service]
        ai[ai_service static]
        speech[speech_service]
        demo[demo_seed]
    end

    subgraph mod [Models]
        weekly[WeeklyList]
        wprog[WeeklyProgress]
        wordp[WordProgress]
    end

    subgraph disk [Persistence]
        datajson[prototype/data]
        fixtures[demo/fixtures PDFs]
    end

    welcome --> authlogic
    dash --> analytics
    dash --> insight
    dash --> progress
    pdfui --> pdf
    pdf --> storage
    learn --> ai
    learn --> speech
    practise --> feedback
    practise --> hints
    practise --> progress
    feedback --> errors
    hints --> ai
    storage --> weekly
    progress --> wprog
    progress --> wordp
    storage --> datajson
    progress --> datajson
    demo --> datajson
    demo --> fixtures
```

## Domain model

Everything meaningful should flow through **WeeklyList** rather than ad-hoc CSV/JSON parsing in the UI.

| Model | Responsibility |
|-------|----------------|
| `WeeklyList` | Term, week, ordered words |
| `WordProgress` | Per-word attempts, hints, correctness |
| `WeeklyProgress` / `PracticeSession` | Sessions and aggregates for a week |

Sample shapes: `sample-data/`. Runtime demo data: `prototype/data/` (seeded, gitignored).

## Deterministic vs advisory

```mermaid
flowchart TB
    subgraph decide [Deterministic — decides]
        V[Validate spelling]
        E[Classify error type]
        S[Score session]
        P[Persist progress]
        A[Authenticate parent]
    end

    subgraph advise [Advisory — advises]
        M[Meaning / tip text]
        H[Level-3 hint text]
        C[Encouragement copy]
        N[Parent narrative text]
    end

    Input[Child attempt / week data] --> decide
    decide --> UIOut[UI feedback + charts]
    advise --> UIOut
```

Demo advisory text is **static** in `ai_service.py`. Live OpenAI is not required and is not wired into the demo path. See [ai-system-design.md](ai-system-design.md).

## Demo mode

- Default on (`SPELLCOACH_DEMO_MODE` unset or true).
- Seeds weekly lists + progress via `services/demo_seed.py`.
- Sidebar **Reset demo data** restores fixtures and clears session.
- PDF fixtures live in `demo/fixtures/` (repo root).

## Mapping to production

| Prototype | Planned production |
|-----------|--------------------|
| `UI/` Streamlit | Next.js |
| `services/` in-process | FastAPI routers / use-cases |
| JSON files | Supabase Postgres (+ storage for PDFs) |
| Streamlit secrets demo login | Real auth providers |
| Static `ai_service` | Optional LLM + same fallbacks |

Design rationale: [design-decisions.md](design-decisions.md).
