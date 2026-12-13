#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Writes the single-line price call to /output/entry.txt, exactly as the
bounty gate expects: UTF-8 text, 1 to 160 characters, one exact USD
figure for Friday 18 December 2026 and the one reason behind it.
"""

import os

# The call, anchored on spot near $47,680 on Sunday 13 December 2026.
# Nine straight red weeks and more than $10B of Q4 long liquidations
# have cleared leveraged longs out; with positioning washed out and
# holiday books thinning, the marginal forced flow into Friday is
# short covering, which lifts price through the $48,500 shelf.
ENTRY = (
    "BTC closes Friday Dec 18 at $49,250: nine red weeks and $10B+ of "
    "Q4 long liquidations washed out positioning, so shorts cover "
    "into thin holiday liquidity."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> str:
    """Write the line where the grader reads it, readable by everyone."""
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
    except OSError:
        # Local dry run outside the sandbox: keep the file beside us.
        path = os.path.join(os.getcwd(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} characters"
    assert "$49,250" in text and "Dec 18" in text
    path = write_entry(text)
    print(text)
    print(f"({len(text)} characters, written to {path})")


if __name__ == "__main__":
    main()
