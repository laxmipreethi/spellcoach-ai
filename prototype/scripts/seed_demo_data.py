"""CLI entry point for seeding demo data."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from services.demo_seed import reset_demo_data


if __name__ == "__main__":
    reset_demo_data()
    print("Demo data seeded successfully.")
    print("Lists: data/Term_1_Week_*.json")
    print("Progress: data/progress/Term_1_Week_*.json")
    print("PDF fixtures: ../demo/fixtures/")
