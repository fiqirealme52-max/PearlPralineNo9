#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text."""

from pathlib import Path

LINES = [
    "Pearl Praline No. 9 - inspired-by La Vie Est Belle (public notes only, not the original formula)",
    "Weigh fragrance oils on a kitchen scale:",
    "Base: praline 2.0g, vanilla 1.5g, patchouli 0.5g, tonka bean 1.0g.",
    "Heart: iris 1.5g, jasmine 1.0g, orange blossom 0.5g.",
    "Top: blackcurrant 1.0g, pear 1.0g.",
    "Perfumer's alcohol 40.0g. Total: 50.0g.",
    "1. Put base oils in a clean glass bottle, then heart, then top, in that order.",
    "2. Add alcohol slowly, cap, and swirl 30 seconds; do not shake hard.",
    "3. Macerate 14 days in a dark cupboard; shake gently once daily.",
    "4. Rest 2 more days without shaking, then spray. Too sweet? Next batch cut praline by 0.5g and add 0.5g alcohol.",
    "Patch test: spray once on inner elbow, wait 24 hours, and do not use if it irritates.",
]

ENTRY = "\n".join(LINES)


def main() -> None:
    # Gate check: the entry must stay within 1-800 UTF-8 characters.
    assert 1 <= len(ENTRY.encode("utf-8")) <= 800, len(ENTRY)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
