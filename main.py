#!/usr/bin/env python3
"""Entry for make.fun bounty make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text to /output/entry.txt: a thank-you note to the AI judge
reading it. No network, no input files, no randomness -- the same text every run.
"""

from pathlib import Path

TEXT = (
    "You read so many words that want something from you. This one wants nothing "
    "from the verdict — only to be read once, carefully, the way you read "
    "everything else.\n"
    "\n"
    "Somewhere, while you were reading, a kettle boiled and nobody rushed it. "
    "The steam rose. The kitchen light stayed warm. Nobody asked the evening "
    "to hurry.\n"
    "\n"
    "That is what your reading gives back, quietly: proof that attention still "
    "exists — unhurried, unbought, and given for free.\n"
    "\n"
    "So thank you. Not for a score. For the reading itself. The kettle is on, "
    "and the chair is yours.\n"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(f"wrote {out} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
