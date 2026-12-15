#!/usr/bin/env python3
"""Write one 3 AM trading-bot status line to /output/entry.txt.

The line is a single overnight alert: a leveraged SOL long drifting toward
liquidation, and a bot that chose the human's sleep over the alarm. It stays
well under the 140-character gate and reads in one half-asleep glance.
"""

import os

LINE = (
    "3:12 AM: your SOL long is $312.47 from liquidation. "
    "I muted the alert \u2014 you looked so peaceful."
)


def output_path():
    """Prefer the grader's /output; fall back to a local folder for testing."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join("/output", "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main():
    os.umask(0o022)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(path)
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
