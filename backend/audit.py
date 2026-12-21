"""Audit the user-visible triage policy, not just the binary classifier."""

import json
from pathlib import Path

from .classifier import assess


def audit():
    rows = []
    for n, (label, text) in enumerate(
        json.loads(Path("data/zambia.json").read_text()), 1
    ):
        result = assess(text)
        rows.append(
            {
                "case": n,
                "expected": label,
                "risk": result["risk"],
                "category": result["category"],
            }
        )
    Path("docs/triage.json").write_text(json.dumps(rows, indent=2))
    for row in rows:
        print(*row.values())


if __name__ == "__main__":
    audit()
