#!/usr/bin/env python3
"""Print the one-line excuse for missing the 9 a.m. call.

A concrete morning scene, not an alarm or traffic cliche: a four-year-old
claims bathroom privacy, takes the phone, and has to be negotiated with
in Goldfish crackers slipped under the door.
"""
import os
from pathlib import Path

ENTRY = (
    "Sorry \u2014 at 8:47 my four-year-old locked herself in the bathroom "
    "for \u201cprivacy like Mom,\u201d with my phone, so at 9:00 I was "
    "sliding Goldfish crackers under the door and negotiating."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader = Path("/output")
    if grader.is_dir() and os.access(grader, os.W_OK):
        return grader
    return Path(__file__).resolve().parent / "output"


def main():
    text = ENTRY.strip() + "\n"
    assert "\n" not in ENTRY.strip(), "entry must be one line"
    assert 1 <= len(text) <= 200, len(text)
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(dest, 0o755)
    except OSError:
        pass
    target = dest / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
