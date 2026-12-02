#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt (or $ENTRY_OUTPUT when set, for local
testing). Deterministic: the same line on every run.
"""

import os
import sys

# Draft v2 (revised): "burned" is a battery's own verb; dropped
# "watching a" so the raccoon lands faster. Same joke, tighter punch.
ENTRY_LINE = (
    "I kept your alarm alive all night and you burned my last percent "
    "on a raccoon stealing a sandwich. Tell the charger I tried."
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = ENTRY_LINE
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
