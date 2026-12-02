#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe built on one pound each of
flour, butter, sugar, eggs and very ripe bananas to /output/entry.txt.

Python 3, standard library only. No network, no extra dependencies.

Run:
    python3 main.py
"""

import os

RECIPE = """ONE POUND BANANA CAKE

Each 1 lb (453 g): flour; softened butter; sugar; eggs, 9 large, room temp; very ripe bananas, black-speckled, 3-4, mashed. Plus 1 tsp baking soda, 1 tsp vanilla, pinch of salt.

Method: Heat oven to 325\u00b0F (165\u00b0C). Grease and line a 9x5-inch (23x13 cm) loaf pan. Cream butter and sugar until pale and fluffy, about 4 min. Beat in eggs one at a time, then banana and vanilla. Fold in flour, soda and salt until just combined; do not overmix. Bake 60-70 min until a skewer comes out clean and the top springs back. Cool 10 min in the pan, then on a rack.

Variations: Chocolate swirl - fold cocoa and chocolate chips through. Walnut-cinnamon streusel - scatter over the top before baking.

Tips: Black-speckled bananas bring the sweetness and deep banana flavour. Keep butter and eggs at room temp so the batter emulsifies and rises evenly. Stop mixing once the flour disappears; overbaking dries it out.

Golden crust, tender moist crumb, deep banana aroma."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
