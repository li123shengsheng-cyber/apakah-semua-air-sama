#!/usr/bin/env python3
"""Apakah semua air sama?

A program that writes one Indonesian one-line answer to ``/output/entry.txt``
for the make.fun bounty
``u-coral-stork-91-apakah-semua-air-sama-09b3382a``.

The brief: answer in ONE line whether all water is the same, and why --
funny, sharp, or poetic, straight to the point, at most 140 characters.
The judge is a witty Indonesian comedy judge, so the line is written in
Bahasa Indonesia: rain water is free, bottled water costs five thousand
rupiah, and tears are paid for with a broken heart -- all wet, different
price, different story.

Run it with no arguments (writes ``/output/entry.txt``)::

    python3 main.py

Options: ``--out <path>`` writes somewhere else, ``--print`` also prints
the line to stdout. Pure standard library, no network, deterministic.
"""

from __future__ import annotations

import argparse
import sys

# The brief's hard cap: the gate accepts 1 to 140 characters, one line.
MAX_CHARS = 140
DEFAULT_OUT = "/output/entry.txt"

# The one line. Built from its three beats so the joke's structure is
# visible in the code, then joined into a single line.
BEATS = [
    "Tidak.",
    "Air hujan gratis, air mineral Rp5 ribu, "
    "air mata dibayar dengan patah hati",
    "sama-sama basah, beda harga, beda cerita.",
]

LINE = BEATS[0] + " " + BEATS[1] + " — " + BEATS[2]


def check_brief(line: str) -> list[str]:
    """Check the line against the brief; return a list of problems."""
    problems: list[str] = []
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if "\n" in line.strip():
        problems.append("answer must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(
            f"line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    # It must answer the question and give a reason why.
    if not line.lower().startswith("tidak"):
        problems.append("line must answer whether all water is the same")
    lowered = line.lower()
    for word in ("air hujan", "air mineral", "air mata"):
        if word not in lowered:
            problems.append(f"line lost its comparison: {word}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-line water answer to entry.txt."
    )
    parser.add_argument(
        "--out", default=DEFAULT_OUT,
        help="where to write the entry (default: %(default)s)",
    )
    parser.add_argument(
        "--print", action="store_true",
        help="also print the entry to stdout",
    )
    args = parser.parse_args(argv)

    problems = check_brief(LINE)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 2

    from pathlib import Path

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    if args.print:
        print(LINE)
    print(f"wrote {out} ({len(LINE)} characters, cap {MAX_CHARS})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
