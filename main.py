#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun entry.

Writes one line (1-140 characters) to /output/entry.txt and prints it.
Python 3 standard library only; deterministic, no network.
"""
import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — the elves wrapped your gift, then wrapped me "
    "by mistake, and Mrs Claus only found me at breakfast."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
