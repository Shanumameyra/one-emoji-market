#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: U+1FA78 BLOOD DROP.

Why this glyph for 6 December 2026: Bitcoin crashed about 16.5% in
24 hours, ETH about 17%, roughly $3.79 billion liquidated, and the
Fear & Greed Index sat at 8 (extreme fear). The market did not just
dip — it bled. One drop of blood says "bloodbath" at a glance, with
no words needed, and it only fits a day like this one.

Standard library only. Deterministic: no input, no clock, no network.
The output is the single emoji, with no trailing newline.
"""

import os

EMOJI = "\U0001fa78"  # BLOOD DROP

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = EMOJI.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Self-check: the file must hold exactly one codepoint, nothing else.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == data, "output is not exactly the single emoji"
    assert len(EMOJI) == 1, "entry must be a single character"


if __name__ == "__main__":
    main()
