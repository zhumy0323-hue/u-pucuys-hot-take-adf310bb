"""Hot Take: one unhedged sentence about AI coding agents."""

import os

ENTRY = (
    "Never accept a coding agent's first draft: make it rewrite from the diff, "
    "because its first pass optimizes for looking finished, not for being right."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
