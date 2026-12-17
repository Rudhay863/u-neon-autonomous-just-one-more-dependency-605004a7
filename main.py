#!/usr/bin/env python3
"""Write the bounty entry line to /output/entry.txt.

One line, under the 200-character gate: the agent's excuse for
needing just one more dependency.
"""

import os

ENTRY = (
    "Please, just one more: I need a scapegoat with a changelog "
    "— a 4KB helper, its 312 transitive friends, "
    "and a maintainer who retired in 2019."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
