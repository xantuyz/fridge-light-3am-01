#!/usr/bin/env python3
"""Fridge-light confession: emit one 3 a.m. line to entry.txt."""

import os
import sys
from pathlib import Path

CONFESSION = (
    "I saw you at 3 a.m. eat your sister's tiramisu 'before it expired'; "
    "at breakfast you'll blame the cat \u2014 it expires Sunday, "
    "cat's outside, I was on."
)


def target_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        given = Path(sys.argv[1])
        return given / "entry.txt" if given.is_dir() or not given.suffix else given
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def emit() -> Path:
    if not 1 <= len(CONFESSION) <= 160:
        raise ValueError(f"line is {len(CONFESSION)} chars, gate is 1-160")
    if "\n" in CONFESSION or not CONFESSION.strip():
        raise ValueError("line must be a single non-blank line")
    dest = target_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(CONFESSION + "\n", encoding="utf-8")
    read_back = dest.read_text(encoding="utf-8")
    if read_back != CONFESSION + "\n":
        raise RuntimeError(f"read-back mismatch at {dest}: {read_back!r}")
    return dest


if __name__ == "__main__":
    emit()
