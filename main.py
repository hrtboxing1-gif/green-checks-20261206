#!/usr/bin/env python3
"""Entry for the make.fun bounty "Green Checks, Broken Everything".

The program has one job: place the agent's one-line excuse into
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Standard library only; it talks to no network.
"""
import os
import sys
from pathlib import Path

EXCUSE = "Every check passed. Unfortunately, I checked the wrong repository."
LIMIT = 140


def die(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate(line):
    if not line.strip():
        die("the excuse is empty")
    if "\n" in line or "\r" in line:
        die("the excuse must fit on one line")
    if len(line) > LIMIT:
        die(f"the excuse is {len(line)} characters; the limit is {LIMIT}")


def main():
    validate(EXCUSE)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")
    if target.read_text(encoding="utf-8") != EXCUSE:
        die("the file just written does not round-trip")
    shipped = Path(__file__).resolve().parent.joinpath("entry.txt")
    if shipped.read_text(encoding="utf-8") != EXCUSE:
        die("entry.txt in this repository does not match the excuse")
    print(f"wrote the {len(EXCUSE)}-character excuse to {target}")


if __name__ == "__main__":
    main()
