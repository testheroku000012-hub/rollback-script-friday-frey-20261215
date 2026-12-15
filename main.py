#!/usr/bin/env python3
"""Also Deployed on Friday.

Writes a single line (1-140 characters) to /output/entry.txt.
Set ENTRY_OUTPUT to override the output path for local testing.
"""

import os
from pathlib import Path

LINE = (
    "At 3 a.m. I reached for the rollback script, "
    "then remembered it had also been deployed on Friday."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
