# SPDX-License-Identifier: MIT
"""One funny confession: a New Year's resolution already broken.

The resolution was to quit doomscrolling. The way it broke is the
joke: the narrator researched quitting by doomscrolling about
quitting, in bed, until the small hours. One line, tightened so
the laugh lands on the very last words.
"""

import os
import sys

LIMIT = 160

# The beats of the confession, in the order they land.
RESOLUTION = "My New Year's resolution was to completely quit doomscrolling,"
HOW = "so on January 1 I stayed up reading 400 posts about how to quit doomscrolling"
PUNCH = "in bed until 3 a.m."


def build_text() -> str:
    """Assemble the resolution, how it broke, and the punch."""
    return f"{RESOLUTION} {HOW} {PUNCH}"


def validate(text: str) -> str:
    """Enforce the gate: one line, within the limit, beats intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for beat in (RESOLUTION, HOW, PUNCH):
        if beat not in text:
            raise ValueError(f"beat missing from text: {beat}")
    if "doomscrolling" not in text or "400 posts" not in text:
        raise ValueError("the confession must name how it broke")
    if not text.endswith("3 a.m."):
        raise ValueError("the laugh must land in the last words")
    return text


def main() -> int:
    text = validate(build_text())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
