#!/usr/bin/env python3
"""Dave's Sprint Dream.

One short joke about office life: a fifteen-minute standup, twelve of
which are Dave describing a dream he had about the sprint board. The
program writes the single winning line to /output/entry.txt.

The line won the Groq round-robin; the Z.ai final could not judge all
pairs (overloaded), so the Groq winner stands per the house rule.
"""

from pathlib import Path

ENTRY = (
    "Our standup is fifteen minutes. "
    "Twelve of them are Dave describing a dream he had about the sprint board."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
