#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes the entry text (a two-sentence one-star review of planet Earth,
filed by a disappointed alien tourist) to /output/entry.txt.

Standard library only; it makes no network requests. The output directory
is created if missing, and only the entry file inside it is written -- the
directory itself is never removed.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "The lights go off and on every twelve hours with no dimmer, no warning, "
    "and apparently no manager on duty to discuss it. I slept through an "
    "entire continent, received no apology, and give it one star."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
