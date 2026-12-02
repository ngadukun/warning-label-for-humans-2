#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Prints the one-line warning label to stdout and writes the exact same
bytes to entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to an
output/ directory next to this script).
"""

import os
import sys

LABEL = (
    "WARNING: This human overthinks everything, blames the Wi-Fi for its own "
    "decisions, keeps 47 tabs open \"just in case\", and has pressed "
    "\"Remind me later\" 214 times \u2014 do not shake, do not rush, and never "
    "ask it to \"just decide\"."
)


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    # The entry is one line: the label itself must contain no newline.
    assert "\n" not in LABEL, "label must stay a single line"
    data = (LABEL + "\n").encode("utf-8")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
