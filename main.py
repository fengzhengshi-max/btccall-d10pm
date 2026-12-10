#!/usr/bin/env python3
"""btccall-d10pm: one-line BTC/USD close call for tomorrow (2026-12-11).

Writes the entry sentence to /output/entry.txt (or $ENTRY_OUTPUT).
Python 3 stdlib only, no network, deterministic.
"""

import os

ENTRY = "Bitcoin closes Dec 11 at $51,250 as a cooler-than-expected US CPI print reignites risk appetite."


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
