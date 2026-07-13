#!/usr/bin/env bash
# Seed demo weekly lists, progress JSON, and PDF fixtures.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT/prototype"

python scripts/seed_demo_data.py "$@"
