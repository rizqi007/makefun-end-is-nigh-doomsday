#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes one line of 1-200 characters: a specific day the world ends
plus a short funny reason for it ending that day. The date and the
cause belong to each other — the joke lands because they fit together.
Standard library only: no network, no model, no randomness.
"""

import os

ENTRY = "The world ends on February 29, 2028, when Leap Day comes to collect the four years we borrowed from it."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
