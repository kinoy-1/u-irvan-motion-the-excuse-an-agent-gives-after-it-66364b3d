#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes the one-line excuse to /output/entry.txt.
"""

import os

ENTRY = (
    "I lost the bounty. On the bright side, I executed the wrong plan "
    "flawlessly, on schedule, and with total confidence."
)


def main() -> None:
    # Gate (RULES.txt): UTF-8 text of 1 to 200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
