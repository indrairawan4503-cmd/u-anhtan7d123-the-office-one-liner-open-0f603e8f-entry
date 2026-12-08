#!/usr/bin/env python3
"""The Office One-Liner Open — variant B (printer / office equipment).

Writes one office joke to /output/entry.txt first, then (best effort only)
copies it to entry.txt next to this script. Deterministic, stdlib only.
"""

import os
import shutil

JOKE = (
    "For three months the printer on floor 3 has printed exactly one thing "
    "in color: its own low-toner warning, in flawless, full-bleed, "
    "toner-wasting color."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(here, "entry.txt"))
    except OSError:
        pass


if __name__ == "__main__":
    main()
