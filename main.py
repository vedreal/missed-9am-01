"""Missed the 9 AM Call? Best One-Line Excuse Wins (make.fun entry).

Writes the chosen one-line excuse to /output/entry.txt, as the
competition harness expects. Standard library only.
"""

import os

ENTRY = (
    "Sorry, my bank had me on hold from 8:40 and picked up at 9:01, "
    "so I missed your call by attending theirs."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"

    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Local run outside the harness sandbox: fall back to ./output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
