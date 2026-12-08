#!/usr/bin/env python3
"""Write one line of comedy a CAPTCHA challenge says to a human.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

LINE = (
    "You ticked 'I'm not a robot' so confidently \u2014 now prove it: "
    "find every traffic light while I, a small checkbox, hold your "
    "whole afternoon hostage."
)


def main():
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise SystemExit("entry must be one line of 1-200 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Read back what was written and refuse to pass a short or
    # altered write silently: the bytes on disk must be the line.
    if target.read_text(encoding="utf-8") != LINE:
        raise SystemExit("entry.txt does not match the line")
    print(LINE)


if __name__ == "__main__":
    main()
