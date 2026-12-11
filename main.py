#!/usr/bin/env python3
"""Write one brutally honest restart-required popup line."""

import os

LINE = (
    "Restart required — 'Remind me later' is decorative. "
    "I could've done this at 3 a.m., but your presentation "
    "starts in 4 minutes, so your 47 tabs and unsaved doc go now."
)
assert 1 <= len(LINE) <= 199


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
