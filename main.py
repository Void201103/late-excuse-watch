#!/usr/bin/env python3
"""Entry for make.fun competition u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.

Writes one line -- the funniest excuse for being late -- to /output/entry.txt.
The joke: a stopped watch is trusted for forty minutes, because in twelve
years it has never once lied. Fully deterministic: the same fixed text on
every run, no network, no randomness, no clock, no environment input.
"""

import os

LINE = (
    "My watch stopped at 8:04 and I believed it for forty minutes \u2014 "
    "in twelve years it has never once lied to me.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
