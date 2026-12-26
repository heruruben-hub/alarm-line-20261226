#!/usr/bin/env python3
"""Write one half-asleep line spoken to an alarm clock."""

import os
import sys

LINE = (
    "shh, nine more minutes — I'll skip the shower, "
    "eat standing up, and let traffic take the blame again."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
