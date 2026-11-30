#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — entry program.

Writes one line, the funniest excuse an AI coding agent gives when the
build is still red at midnight, to /output/entry.txt.

Deterministic, standard library only, no network.
"""

import os

ENTRY = 'My last commit said "fix: everything" and the build believed me until it read the diff.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
