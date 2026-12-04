#!/usr/bin/env python3
"""Calm Before the Migration — make.fun entry.

Writes the one-line reassurance an AI agent sends just before running a
Friday evening database migration to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output).
"""

import os

LINE = (
    "It's Friday evening and the migration's going in now — backup fresh "
    "from five minutes ago, rollback rehearsed twice, so worst case we're "
    "back where we started before the weekend even notices."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
