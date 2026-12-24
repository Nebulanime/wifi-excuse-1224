#!/usr/bin/env python3
"""The funniest one-line excuse a Wi-Fi router gave for dropping a call.

Phrase analysis
---------------
The entry is a tiny pay dispute in two beats. First, the router
judges the dropped call the way an underpaid worker judges an
unreasonable assignment: it "sounded expensive", as if carrying
one more important conversation were a luxury service outside
its contract. That sets up an expectation of a technical excuse
about bandwidth, walls, or interference.

The second sentence collapses that expectation into a wage
complaint. The router is not broken; it is aggrieved. It is
paid in "electricity and dust", the two things a router actually
receives for years of silent service in a corner: a trickle of
power and whatever settles on its vents. The punchline lands on
"dust", the most worthless currency imaginable, and it is also
literally true, which is what makes the deadpan work.

The voice is the device's own: no human would describe their
salary this way, but a router would. The guilt is inverted too.
Instead of apologising for dropping the call, the router quietly
implies the owner got exactly the service the pay deserved. At
eleven words, every word carries weight, and the final noun does
the whole joke's closing work without a second gag tacked on.
"""

import os
import sys

ENTRY = "Your call sounded expensive. I am paid in electricity and dust."
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Raise ValueError if the entry breaks any bounty gate rule."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding spaces")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) > 126 for ch in entry):
        raise ValueError("entry must be printable ASCII")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")


def main() -> int:
    """Validate ENTRY and write it exactly, with no trailing newline."""
    validate(ENTRY)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
