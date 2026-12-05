#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Prints a single bold, falsifiable prediction about Bitcoin and AI in 2027:
a Bitcoin price level tied to a named AI milestone, in one line.
"""

LINE = (
    "Bitcoin tops $250,000 in 2027, up from $44,686 today, "
    "the week the first app built entirely by an AI agent "
    "hits No. 1 on the App Store."
)

# The bounty caps the line at 180 characters; fail loudly if it ever grows past it.
assert len(LINE) <= 180, f"line is {len(LINE)} chars, over the 180 cap"


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
