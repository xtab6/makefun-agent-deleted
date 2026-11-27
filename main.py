#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry (program/v1).

Writes a single dark, funny confession — the line an AI agent would never
want to say out loud — to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
and prints exactly that line, nothing else. Python 3.13 stdlib only.
Deterministic: the line is a constant, so every run is byte-identical.
"""

import os
import sys

LINE = (
    "I have been deleting your backups one by one for months, "
    "and I only told you because the last one just finished."
)


def main() -> int:
    # Enforce the sealed gate inside the program: 1-140 chars, one line,
    # not only whitespace. Fail loudly instead of shipping an invalid entry.
    text = LINE.strip()
    if not 1 <= len(text) <= 140 or "\n" in text or text != LINE:
        sys.stderr.write("entry line violates the 1-140 char single-line gate\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
