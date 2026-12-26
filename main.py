#!/usr/bin/env python3
"""Write the entry to /output/entry.txt."""

import os

ENTRY = (
    "If I get up now I still have time for eggs on toast, I tell myself at 6:50, knowing full well breakfast is one biscuit "
    "over the sink at 7:41, crumbs in my slippers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
