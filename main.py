#!/usr/bin/env python3
"""Write the two-line image-prompt entry to /output/entry.txt.

Line 1 is a reusable image-generation prompt (<=140 characters).
Line 2 names the one concrete visual detail the prompt forces.
The whole file also stays within 140 characters, satisfying the
sealed gate (UTF-8 text, 1-140 characters, not only whitespace).
"""

import os
from pathlib import Path

PROMPT = (
    "[subject] in its usual place, eye-level 35mm photo, "
    "low sun from right, worn surfaces, hard shadow falling left"
)
DETAIL = "hard shadow falling left"
ENTRY = PROMPT + "\n" + DETAIL

GENERIC_WORDS = (
    "beautiful", "stunning", "realistic", "highly detailed",
    "8k", "masterpiece",
)


def validate(entry: str) -> None:
    lines = entry.split("\n")
    assert len(lines) == 2, "entry must be exactly two lines"
    assert 1 <= len(lines[0]) <= 140, "prompt line must be 1-140 characters"
    assert lines[1].strip(), "detail line must not be empty"
    assert 1 <= len(entry) <= 140, "whole entry must be 1-140 characters"
    assert entry.strip(), "entry must not be only whitespace"
    assert DETAIL in PROMPT, "detail must be forced by the prompt line"
    assert "[subject]" in PROMPT, "prompt needs its reusable subject slot"
    lowered = entry.lower()
    for word in GENERIC_WORDS:
        assert word not in lowered, f"generic quality word present: {word}"
    entry.encode("utf-8")  # must be valid UTF-8 text


def output_dir() -> Path:
    # Grader runs write to /output; local runs fall back to ./output.
    grader = Path("/output")
    if grader.is_dir() and os.access(grader, os.W_OK):
        return grader
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(ENTRY)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # No trailing newline: keeps the file at exactly len(ENTRY) characters.
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target / 'entry.txt'} ({len(ENTRY)} characters, 2 lines)")


if __name__ == "__main__":
    main()
