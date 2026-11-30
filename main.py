#!/usr/bin/env python3
"""Entry for make.fun — The Solana One-Liner Open.

Writes a single line of copy pitching Solana to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, no network,
deterministic: the same line every run.
"""

import os
import sys

# The pitch: Solana's throughput and near-zero fees — thousands of
# transactions processed in parallel for fractions of a cent.
LINE = "On Solana, a thousand transactions clear in a blink, each for less than a penny."

MAX_CHARS = 200


def main() -> int:
    # Gate self-check: UTF-8, 1-200 chars, not only whitespace, single line.
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"error: line is {len(LINE)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    LINE.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Read back and verify the file holds exactly the intended line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: written file does not match the intended line",
              file=sys.stderr)
        return 1

    print(f"Wrote {len(LINE)}-character line to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
