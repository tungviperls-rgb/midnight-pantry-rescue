#!/usr/bin/env python3
"""Write a midnight pantry rescue recipe card to the output directory."""

import os
from pathlib import Path


RECIPE_CARD = """Midnight Chili Crisp Egg Fried Rice
12:40 a.m., rain on the window, fridge nearly bare: this turns leftover rice into a hot, crisp-edged bowl in 8 minutes.

Serves 1. You need: 200 g cold cooked rice, 1 egg (50 g), 80 g frozen peas, 2 spring onions, 15 ml soy sauce, 5 ml sesame oil, 10 g chili crisp, 15 ml neutral oil, 2 g sugar, 1 g black pepper.

1. Beat the egg with sugar and pepper. Heat a wide pan on high for 1 minute; add 10 ml oil.
2. Pour in egg, scramble 30 seconds until just set, then tip onto a plate.
3. Add remaining 5 ml oil, rice and peas (no thawing). Spread flat, break up clumps, leave untouched 2 minutes so grains crisp.
4. Stir, add soy sauce around the pan edge, fry 1 minute. Return egg, tear into ribbons.
5. Off heat, add sesame oil, chili crisp and sliced spring onions. Rest 1 minute.

Pro tip: Cold, dry rice is the secret. Fresh rice? Spread it on a plate and fan 5 minutes; wet rice steams, never fries.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE_CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
