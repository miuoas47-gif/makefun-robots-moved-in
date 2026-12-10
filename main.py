#!/usr/bin/env python3
"""One-line joke entry for make.fun's "The Robots Moved In" contest.

Run with no arguments. Writes exactly one line -- the joke -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and exits 0.

The output is fully deterministic: the joke is a fixed string, there is
no clock, no randomness, no network access and no unordered iteration.
Only the Python standard library is used.
"""

import os

JOKE = (
    "The robots moved in next door and filed a noise complaint "
    "against themselves for vacuuming at 3 a.m."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
