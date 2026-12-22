#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by J'adore (cap 900 characters).

Original inspired-by blend from the public notes, not the
proprietary formula. Every named note gets grams or drops for one
10 ml bottle; mixing runs base to heart to top as the brief
asks, with maceration and a patch-test note. Hand-written
2026-12-22 after yesterday's kitchen-perfume entry scored.
"""
import os
from pathlib import Path

# Revised by hand: alcohol split so oils dissolve in order, and
# the water goes in last so nothing clouds before its time.
LINE = (
    "Golden Hour, 10 ml: in 7 g perfumer's alcohol stir base "
    "first — musk 6 drops, vanilla 4, cedar 3, blackberry 2. "
    "Add heart: jasmine 6, lily-of-the-valley 4, tuberose 3, "
    "freesia 3, rose 4, orchid 2, plum 2, violet 2. Finish "
    "with top: pear 5, melon 3, magnolia 4, peach 3, mandarin "
    "4, bergamot 4. Top up with 2 g distilled water, cap, "
    "shake 30 seconds, rest dark 14 days, shaking daily. "
    "Patch-test one drop inside the elbow for 24 hours; stop "
    "if it itches or reddens."
)


def check_line(line):
    assert "\n" not in line
    assert 1 <= len(line) <= 900, len(line)
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley",
                 "tuberose", "freesia", "rose", "orchid", "plum",
                 "violet", "musk", "vanilla", "cedar", "blackberry"):
        assert note in line, note
    assert "Patch-test" in line and "14 days" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
