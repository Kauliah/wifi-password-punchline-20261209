#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint.

A program that writes one punchline about Wi-Fi passwords to
<output-dir>/entry.txt (default /output/entry.txt). The joke is a small
self-inflicted disaster: the narrator changes the Wi-Fi password to
one he will never forget, and the punchline is that he has not been
online since. The password is the thing the joke turns on -- the
"unforgettable" password is what locks him out -- and the snap lands
in the second sentence, which re-reads the first sentence as a
mistake instead of a plan.

The entry is a single line of 1 to 140 characters, because that is
what the gate checks, and the judge compares it two at a time against
other Wi-Fi password jokes, weighing first whether it is really about
Wi-Fi passwords, then how unexpected the turn is, then how tight the
wording is, then whether it is worth repeating to a friend.
"""

import argparse
import os
import sys

# The punchline, built from its two beats so the turn is visible: the
# setup (a password chosen to be unforgettable) and the snap (the
# narrator locked out of his own network ever since).
SETUP = "I changed the Wi-Fi password to one I'd never forget."

SNAP = "I haven't been online since."

MIN_CHARS = 1
MAX_CHARS = 140

DEFAULT_OUTPUT_DIR = "/output"


def build_punchline() -> str:
    """Assemble the one-line punchline from its two beats.

    The order is the joke's order: the setup first, then the snap that
    turns the setup into the narrator's own defeat.
    """
    return f"{SETUP} {SNAP}"


def validate(punchline: str) -> list[str]:
    """Check the punchline against the gate: one line, 1-140 characters.

    An empty line or one longer than 140 characters is refused before
    anything is written, so a bad line never lands in the entry file.
    """
    problems: list[str] = []
    if not punchline.strip():
        problems.append("punchline is empty or only whitespace")
    if len(punchline) < MIN_CHARS or len(punchline) > MAX_CHARS:
        problems.append(
            f"punchline is {len(punchline)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in punchline.strip():
        problems.append("punchline must be a single line")
    return problems


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse the command line: only the output directory is configurable."""
    parser = argparse.ArgumentParser(
        description="Write the Wi-Fi password punchline to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=DEFAULT_OUTPUT_DIR,
        help=f"directory to write entry.txt into (default: {DEFAULT_OUTPUT_DIR})",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    punchline = build_punchline()
    problems = validate(punchline)
    if problems:
        for problem in problems:
            print(f"invalid punchline: {problem}", file=sys.stderr)
        return 1

    os.makedirs(args.output_dir, exist_ok=True)
    path = os.path.join(args.output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(punchline)

    print(punchline)
    print(f"({len(punchline)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
