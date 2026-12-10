#!/usr/bin/env python3
"""Donut Duel entry: writes one complete glazed yeast ring donut recipe.

The program writes the recipe to /output/entry.txt on every run. The text is
hardcoded, so the output is identical on every run: no randomness, no network,
no clock reads.
"""

import os
import shutil

RECIPE = """Classic Glazed Yeast Ring Donuts (makes 12)

Dough: 500g bread flour, 60g caster sugar, 7g instant yeast, 8g fine salt, 2 eggs (100g), 180ml warm milk (40°C), 60g soft unsalted butter, 1 tsp vanilla extract.
Glaze: 150g icing sugar, 3 tbsp milk, 1/2 tsp vanilla extract, pinch of salt.

1. Mix flour, sugar, yeast and salt in a large bowl. Add eggs, milk and vanilla; knead 8 min until smooth and elastic.
2. Work in the butter a little at a time; knead 5 min more until glossy. Cover and rise 60 min at 24°C until doubled in size.
3. Roll the dough 1cm thick. Cut 12 rings with an 8cm cutter and a 3cm hole cutter; re-roll the scraps once. Rest 30 min until puffy.
4. Heat neutral oil to 180°C in a deep pan. Fry 3 donuts at a time, 60 sec per side, until deep golden. Drain on a wire rack for 5 min.
5. Whisk the glaze ingredients until smooth and runny. Dip the top of each warm donut, let the excess drip off, and set 10 min until the glaze firms. Best eaten the same day."""

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear the output directory's contents one entry at a time. Never
    # remove /output itself: the grader mounts it as a volume, and removing
    # a mount point fails the run.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote /output/entry.txt")


if __name__ == "__main__":
    main()
