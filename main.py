#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes one line (at most 25 words, at most 200 characters) to
entry.txt: a house cat formally resigning from living with its human.
Three micro-violations, filed as a memo, played completely straight.
"""
import os
from pathlib import Path

TEXT = (
    "Effective today, I resign: the bowl showed its bottom, "
    "the door I demanded stayed shut, and you petted me exactly one stroke too many."
)


def main() -> None:
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    assert 1 <= len(TEXT) + 1 <= 200, len(TEXT) + 1
    assert "\n" not in TEXT
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    try:
        mirror = Path("output")
        mirror.mkdir(parents=True, exist_ok=True)
        (mirror / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
