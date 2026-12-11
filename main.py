#!/usr/bin/env python3
"""Brown-butter vanilla yeast donuts (makes 12): writes one recipe to /output/entry.txt.

Deterministic: the same recipe text is written on every run."""

import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

RECIPE = """Brown-Butter Vanilla Yeast Donuts (makes 12)

Dough: 500 g bread flour, 60 g sugar, 7 g instant yeast, 8 g salt, 250 ml warm milk (40C), 1 egg, 60 g brown butter, 1 tsp vanilla extract, 1/4 tsp nutmeg.

1. Melt butter until nutty and brown; cool 5 min. Whisk flour, sugar, yeast, salt and nutmeg.
2. Add milk, egg, vanilla and butter; knead 8 min until smooth and elastic.
3. Cover; rise 60 min until doubled in size.
4. Roll 1 cm thick; cut 12 rings (8 cm, 3 cm hole). Rest 30 min until puffy.
5. Fry in 5 cm oil at 175C, 75 sec per side, until deep golden. Drain 2 min on a rack.

Glaze: 120 g icing sugar, 30 g brown butter, 30 ml milk, 1/2 tsp vanilla. Whisk smooth; dip warm donuts and let set 10 min.
"""


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
