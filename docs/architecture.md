# SpellCoach AI — Architecture

## Overview

SpellCoach AI is a Streamlit prototype with clear separation of concerns:

```mermaid
flowchart TB
    subgraph ui [UI Layer]
        APP[app.py orchestrator]
        AUTH[auth_view]
        PARENT[parent_dashboard]
        CHILD[learning_mode / practice_mode]
    end

    subgraph services [Services Layer]
        PDF[pdf_service]
        PROGRESS[progress_service]
        ANALYTICS[progress_analytics]
        ERR[error_classifier]
        FEEDBACK[feedback_service]
        INSIGHT[parent_insight_service]
        AI[ai_service static demo content]
    end

    subgraph data [Local Data]
        LISTS[data/*.json]
        PROG[data/progress/*.json]
    end

    APP --> AUTH
    APP --> PARENT
    APP --> CHILD
    PARENT --> PDF
    PARENT --> ANALYTICS
    PARENT --> INSIGHT
    CHILD --> FEEDBACK
    CHILD --> PROGRESS
    FEEDBACK --> ERR
    PROGRESS --> PROG
    PDF --> LISTS
    ANALYTICS --> PROG
    CHILD --> AI
```

## Deterministic vs generative

| Deterministic (always local) | Generative (optional, future) |
|------------------------------|-------------------------------|
| Spelling validation | AI meanings |
| Error classification | AI hints level 3 |
| Scoring and mastery rules | Parent narrative variants |
| Progress persistence | Encouragement variety at scale |
| Dashboard insights | |

The demo runs fully on deterministic logic with static fallback content in `ai_service.py`.

## Domain model

- **WeeklyList** — term, week, words
- **PracticeSession** — attempts, hints, per-word results
- **WordProgress** — attempts, hints, correctness

## Demo mode

- Enabled by default (`SPELLCOACH_DEMO_MODE` unset or `true`)
- Seeds three weekly lists and progress via `services/demo_seed.py`
- **Reset demo data** in sidebar restores fixtures

## Production path

This prototype maps to the approved migration plan:

- **Next.js** — UI
- **FastAPI** — services layer
- **Supabase** — auth, Postgres, storage

Business logic in `services/` is designed to port with minimal changes.
