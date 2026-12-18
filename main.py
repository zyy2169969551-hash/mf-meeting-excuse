"""Meeting excuse entry: one line, checked against the bounty limits."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, my reminder popped up, I hit snooze, and my entire "
    "sense of responsibility apparently did too."
)
MAX_CHARS = 150
MAX_WORDS = 20


def check(line: str) -> None:
    words = line.split()
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")
    if len(words) > MAX_WORDS:
        raise ValueError(f"excuse is {len(words)} words, limit is {MAX_WORDS}")
    if "\n" in line:
        raise ValueError("excuse must stay on one line")


def main() -> None:
    check(EXCUSE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
