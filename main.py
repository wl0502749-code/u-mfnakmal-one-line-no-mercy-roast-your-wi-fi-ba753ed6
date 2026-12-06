#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line (at most 180 characters) to /output/entry.txt.
Deterministic, no network, no input files: the line is baked in.
"""

import os

ROAST = (
    "My Wi-Fi shows full bars, then drops the call that matters and blinks at me "
    "like I imagined it \u2014 my router isn\u2019t broken, it\u2019s gaslighting me."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 180, f"roast is {len(text)} chars, must be 1-180"
    assert text.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
