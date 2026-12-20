"""The houseplant files its resignation: one quiet line from the shade."""

import os
from pathlib import Path

# It stopped asking a while ago. The plastic one never had to.
LINE = (
    "The fake plant sits closer to the window. I understand. "
    "It never asks you for anything either."
)


def output_path() -> Path:
    """Grader writes to /output; local checks may redirect the folder."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_line(line: str) -> str:
    """Hold the line to the gate: one line, 1..160 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, cap is 160")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    if line != line.strip():
        raise ValueError("line must carry no padding at either end")
    return line


def main() -> None:
    output_path().write_text(check_line(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
