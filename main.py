#!/usr/bin/env python3
"""Hot Take entry writer.

Writes one unhedged sentence on AI coding agents to entry.txt.
Standard library only. The output directory defaults to /output and can
be overridden with MAKEFUN_OUTPUT_DIR (the grader's convention).
"""

import os

ENTRY = (
    "AI coding agents turned senior engineers into full-time reviewers "
    "of code nobody wrote and nobody fully understands."
)

# The gate requires 1-199 characters of non-whitespace UTF-8 text.
# Fail loudly here instead of shipping an entry the gate would refuse.
assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry out of gate bounds"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
