#!/usr/bin/env python3
"""Kitchen Perfumery entry: write the inspired-by perfume recipe text.

The recipe is assembled from its perfume layers (top, heart, base) plus
the mixing steps and safety note, then validated before writing.
Standard library only.
"""

import os
import sys

LIMIT = 800

OPENING = "JOY, WEIGHED. 30g inspired-by blend (not the original formula): "
ALCOHOL = "perfumer's alcohol 24.4g; "
TOP = "blackcurrant bud absolute 0.3g, pear accord 0.6g; "
HEART = "iris butter 0.5g, jasmine absolute 0.7g, orange blossom absolute 0.5g; "
BASE = "praline accord 1.2g, vanilla absolute 1.0g, patchouli oil 0.4g, tonka absolute 0.4g. "
STEPS = (
    "1) Weigh base into amber glass, stir. "
    "2) Add heart, then top, then alcohol. "
    "3) Cap, shake 30s, rest dark and cool 14 days; shake daily the first week. "
    "4) Chill overnight, paper-filter, bottle, rest 3 more days. "
)
VARIANT = "Sweeter: +0.2g praline, -0.2g alcohol. "
SAFETY = (
    "Safety: patch-test diluted on inner elbow for 24h; "
    "stop if itching or redness, keep off broken skin; flammable."
)


# Grams in recipe order: alcohol, top, heart, base. Must total 30g.
GRAMS = (24.4, 0.3, 0.6, 0.5, 0.7, 0.5, 1.2, 1.0, 0.4, 0.4)


def build_text():
    total = round(sum(GRAMS), 1)
    if total != 30.0:
        raise ValueError(f"ingredients total {total}g, expected 30.0g")
    parts = [OPENING, ALCOHOL, TOP, HEART, BASE, STEPS, VARIANT, SAFETY]
    return "".join(parts)


def validate(text):
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > LIMIT:
        raise ValueError(f"entry text is {len(text)} chars, over limit {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    text.encode("ascii")  # raises UnicodeEncodeError on non-ASCII


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    text = build_text()
    validate(text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise RuntimeError("read-back does not match entry text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
