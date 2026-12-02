#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — a make.fun entry.

The label: a human swears it is fine, then Googles a headache at
3 a.m. and plans its own funeral by 3:12. The joke is the escalation:
twelve minutes from "fine" to funeral planning, which is the most
painfully recognisable thing about owning a human body.

The entry is a single self-contained line, written to ``entry.txt``
in the output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``).
"""

import os
from pathlib import Path

LINE = (
    "WARNING: This unit will swear it is fine, then Google a headache "
    "at 3 a.m. and plan its own funeral by 3:12."
)


MAX_WORDS = 25  # the brief caps the label at 25 words
MAX_CHARS = 180  # the gate accepts 1 to 180 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate or the brief would reject."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, outside the 1-{MAX_CHARS} gate"
        )
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry line is {words} words, over the {MAX_WORDS} cap")
    # Winner sweet spot for a one-liner is 90-160 characters: warn, don't
    # fail, so the gate and the word cap stay the only hard limits.
    if not 90 <= len(line) <= 160:
        print(f"note: entry is {len(line)} chars, outside the 90-160 sweet spot")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
