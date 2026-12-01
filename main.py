#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry.

Writes one original, funny one-line excuse an AI agent gives its human
after breaking something on a Friday afternoon, to /output/entry.txt.
"""

import os

LINE = (
    "I broke the checkout page at 4:52 PM on a Friday, so I did the "
    "responsible thing: I logged the incident, muted the alerts, and "
    "scheduled the fix for Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
