# Changelog

All notable changes to SpellCoach AI are documented here. Versions before 1.0 describe the prototype’s evolution; **1.0-demo** is the current portfolio demo release.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0-demo] — 2026-07

### Added

- Portfolio-oriented repository layout (`prototype/`, `demo/`, `docs/`, `sample-data/`, `screenshots/`, `scripts/`)
- Demo mode with seed / reset and public parent demo credentials
- Demo PDF fixtures (Term 1 Weeks 1–4) and sample WeeklyList / progress JSON
- Parent dashboard insights and Altair progress charts
- Deterministic error classification with child-friendly educational feedback
- Progressive hints; Learning Mode static meanings / tips / TTS
- GitHub Actions CI (pytest on Python 3.11 and 3.12)
- Documentation: architecture, AI system design, design decisions, demo script, limitations, roadmap
- Open-source meta: CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, CHANGELOG

### Clarified

- Educational “AI” content is **static** in `ai_service.py` for the demo
- OpenAI client package may be present for future use; live OpenAI is not the demo path
- Children enter without login; optional child PIN remains planned only

## [0.2] — 2026

### Added

- PDF upload validation and spelling-word extraction (`pdf_service`)
- Error classifier and feedback service
- Hint levels and progress analytics foundations
- Expanded practice / learning UX

### Changed

- Stronger separation of UI vs services vs models

## [0.1] — 2026

### Added

- Initial Streamlit orchestrator (`app.py`)
- WeeklyList model and local JSON storage
- Basic Learning Mode and Practice Mode
- Early parent / child navigation

[1.0-demo]: https://github.com/laxmipreethi/spellcoach-ai
[0.2]: https://github.com/laxmipreethi/spellcoach-ai
[0.1]: https://github.com/laxmipreethi/spellcoach-ai
