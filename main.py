#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes one line of plain text naming the better store of value a year
from today, with the reasoning in the same line.

Candidates weighed (judge criteria: clear pick, concrete mechanism,
own angle, tight wording, main risk faced):

1. Gold via central-bank buying vs quantum-custody headlines (153
   chars, over the 140 gate).
2. Bitcoin contrarian at $42k after a 58% washout (148 chars, over;
   also leans on a rebound call rather than store-of-value mechanics).
3. Gold via vault settlement vs leveraged perp liquidations (144
   chars, over).
4. Bitcoin via fixed supply once real yields peak (127 chars, valid,
   but the halving bid is a recycled slogan and the timing of a yield
   peak is a guess).
5. Gold via the Dec 2026 quantum scare itself: gold held above
   $3,750 while Bitcoin fell 14% intraday on post-quantum migration
   headlines. Specific to this moment, names the real-yield risk to
   gold, and lands on a custody mechanism (no code migration) that
   plausibly persists for a year. Chosen, trimmed to 137 chars.
"""

from pathlib import Path

ENTRY = (
    "Gold: it held above $3,750 while Bitcoin fell 14% on quantum "
    "headlines; real yields may cap it, but vault demand needs no "
    "code migration."
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert text.startswith("Gold"), "entry must name its pick"
    payload = text + "\n"
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload, encoding="utf-8")
    except OSError:
        out = Path("./entry.txt")
        out.write_text(payload, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
