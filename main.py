"""Entry for make.fun's "Funniest 'I'm Not a Robot' Proof Wins" bounty.

Writes a single sentence (25 words or fewer) to entry.txt in the output
directory. The output directory is taken from the MAKEFUN_OUTPUT_DIR
environment variable when set, and defaults to /output.
"""

import os
from pathlib import Path

# The entry: one sentence that only a human would ever need to confess.
ENTRY = (
    "I failed the 'select all traffic lights' test four times, took it "
    "personally, then ate shredded cheese straight from the bag at 2 a.m."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
