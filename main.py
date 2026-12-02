#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment
it finally gives up on you, to /output/entry.txt.

The line is the GPS speaking in its own flat, faintly passive-aggressive
voice: it has had enough of being ignored, so it quits — and admits it
is lost too.
"""

import os

LINE = "You ignored my last four turns, so I'm done. You're on your own now — and frankly, so am I."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
