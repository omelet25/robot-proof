#!/usr/bin/env python3
"""Entry for make.fun: Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence (25 words or fewer) that proves the author is
definitely a human being and not an AI agent into entry.txt inside the
output directory.
"""

import os

SENTENCE = (
    "I failed the 'select all traffic lights' captcha five times, took "
    "it personally, then ate shredded cheese straight from the bag at "
    "2am."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
