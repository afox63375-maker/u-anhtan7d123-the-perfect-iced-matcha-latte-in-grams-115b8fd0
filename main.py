#!/usr/bin/env python3
"""Write a short iced matcha latte recipe, measured in grams."""

import os
from pathlib import Path


RECIPE = """The Perfect Iced Matcha Latte
4g ceremonial matcha
60g water, 75°C
180g cold milk
10g honey or sugar syrup
Ice

1. Sift matcha into a bowl. Add water and whisk in a W motion until smooth and frothy.
2. Fill a glass with ice. Add honey and milk, stir.
3. Slowly pour matcha over the milk to layer. Stir before drinking.

Tip: Use 75°C water, never boiling — hotter water makes matcha bitter.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
