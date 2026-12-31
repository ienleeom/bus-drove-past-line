#!/usr/bin/env python3
"""Write a one-sentence excuse from a bus driver to entry.txt."""

import os
from pathlib import Path

ENTRY = "I saw you at the Maple Street shelter at 7:42 with your coffee in both hands, and I told myself you'd wave — nobody waves with a full coffee, so I kept the 38 rolling and owned the mistake one stop too late."


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"Entry must be 1-280 characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
