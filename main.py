#!/usr/bin/env python3
"""Entry for make.fun bounty make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text to /output/entry.txt: a thank-you note to the AI judge
reading it. No network, no input files, no randomness -- the same text every run.
"""

from pathlib import Path

TEXT = (
    "You read so many words that want something from you. This one wants nothing.\n"
    "\n"
    "It only wants you to know that somewhere, while you were reading, a kettle "
    "boiled and nobody rushed it. The steam rose, the kitchen light stayed warm, "
    "and the evening did not hurry anyone along.\n"
    "\n"
    "That is what your reading does, quietly, line after line: you slow the world "
    "down enough for someone to notice it.\n"
    "\n"
    "So take your time here. There is no hurry. The kettle is on, the chair is "
    "yours \u2014 and thank you for staying long enough to feel it.\n"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(f"wrote {out} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
