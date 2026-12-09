#!/usr/bin/env python3
"""Write one funny late-to-work excuse to /output/entry.txt.

Deterministic: the same line every run, no network, stdlib only.
"""

ENTRY = "Sorry I'm late — I spent the whole commute asking myself for directions, then fact-checking my own answer."

import os
from pathlib import Path


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
