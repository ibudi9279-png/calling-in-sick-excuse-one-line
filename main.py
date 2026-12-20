#!/usr/bin/env python3
"""Write the one-line sick excuse entry.

Candidate selection: about ten excuses were drafted and the stock field
premises (immune system unionising, smartwatch crash alerts, Roomba
hostage-taking, cats filing sick notes) were discarded first, because
thousands of entries use them. The survivors were ranked on the lessons
from past losses: the narrator's own domestic shame rather than a third
party's fault, a concrete cost or negotiation, a witness who reacts, and
one rare specific detail instead of three generic ones. The meat
thermometer reading "medium rare" is that rare detail; Mum charging
money for her silence supplies the cost, negotiation, and witness.
Revision after the first test: "tell no one" was a flat close, so the
threat became a photo headed for the family group chat — a second,
social consequence that spends the character budget (154 of 160) on
the witness reacting rather than on more setup.
"""

import os
import sys

LINE = (
    "Can't come in: I took my temperature with the meat thermometer, "
    "it beeped 'medium rare,' and Mum wants \u00a310 not to send the photo "
    "to the family group chat."
)


def validate(line):
    """Gate: UTF-8 text of 1 to 160 characters, one line, not blank."""
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    line.encode("utf-8")
    return line


def main():
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
