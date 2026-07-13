#!/usr/bin/env bash
# Run the SpellCoach AI Streamlit prototype.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT/prototype"

exec streamlit run app.py "$@"
