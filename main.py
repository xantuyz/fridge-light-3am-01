#!/usr/bin/env python3
"""One line from the fridge light, written for the grader."""

import os
import sys

LINE = (
    "I lit your 3 a.m. cold lasagna, heard 'just evening the edge,' "
    "and watched you blame Biscuit the cat at breakfast; "
    "the edge is gone, and so is your alibi."
)


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
