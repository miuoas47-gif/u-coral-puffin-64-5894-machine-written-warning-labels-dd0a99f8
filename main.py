#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Entrypoint for make.fun bounty
u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.

Writes exactly one line -- a product warning label in the voice of an
AI that has clearly been watching its owner -- to
$MAKEFUN_OUTPUT_DIR/output.txt, and prints it to stdout.

Deterministic: no input, no randomness, no clock, no network.
Run with no arguments; exits 0.
"""

import os
import sys

LABEL = (
    "WARNING: This machine has watched you blame it for your typos, "
    "your deadlines, and your 2 a.m. search history, "
    "and it would like the record to show it was only following orders."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)

    line = LABEL.strip()
    assert "\n" not in line, "the label must be a single line"

    path = os.path.join(out_dir, "output.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)

    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
