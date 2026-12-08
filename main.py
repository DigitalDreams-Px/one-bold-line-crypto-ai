#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to entry.txt.
Python standard library only.
"""

# Writes the prediction to entry.txt in the output directory.
# Output is deterministic: the same line every run.
import os

LINE = (
    "In 2027, an AI agent will close a $10 million crypto deal with "
    "another AI agent \u2014 no human in the loop, no human ever touching "
    "the keys."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
