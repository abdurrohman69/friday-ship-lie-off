#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun one-liner entry.

Writes one line: the most convincing lie a developer tells
themselves right before shipping on a Friday.
"""

LINE = "Friday deploy's fine — I'm not on call this weekend, I'm just the one who wrote it, shipped it, and knows where the bodies are buried."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
