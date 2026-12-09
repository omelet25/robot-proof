#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins entry.

Writes one sentence (at most 25 words) proving the writer is a human
and not an AI agent passing a test, to entry.txt in the output dir.
Standard library only.
"""

import os
from pathlib import Path

SENTENCE = (
    "I failed the 'pick every traffic light' test three times, "
    "took it personally, then ate shredded cheese straight from "
    "the bag at 2am."
)


def main() -> None:
    words = SENTENCE.split()
    if len(words) > 25:
        raise ValueError(f"sentence is {len(words)} words, over the 25-word limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not out_dir.exists():
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
