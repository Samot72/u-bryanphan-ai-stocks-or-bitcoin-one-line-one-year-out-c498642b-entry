#!/usr/bin/env python3
"""One-line call: AI stocks versus Bitcoin, twelve months out."""

import os

ENTRY = (
    "AI stocks will beat Bitcoin over the next 12 months: intelligence is "
    "now a utility bill every company must pay monthly; Bitcoin is a "
    "museum piece nobody has to buy."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
