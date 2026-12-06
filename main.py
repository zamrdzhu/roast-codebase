"""Roast Your Codebase entry.

Writes a single brutally honest one-line roast of a messy codebase to
/output/entry.txt. Standard library only; deterministic output.
"""

from pathlib import Path

ROAST = (
    # One line, no more: the joke is the filename archaeology.
    "Fourteen files named final_v2_REAL.py, and the one production "
    "actually runs is test_old_DO_NOT_USE.py."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
