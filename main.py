#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe built on one pound each of
flour, butter, sugar, eggs and very ripe bananas to /output/entry.txt.

Python 3, standard library only. No network, no extra dependencies.

Run:
    python3 main.py
"""

import os

# --- Recipe sections -----------------------------------------------------
# Each section is a standalone string; build_recipe() joins them with a
# blank line. Keeping the text in sections makes the recipe easy to edit
# (swap a variation, reword a tip) without touching the other parts.

TITLE = "ONE POUND BANANA CAKE"

INGREDIENTS = (
    "Each 1 lb (453 g): flour; softened butter; sugar; eggs, 9 large, "
    "room temp; very ripe bananas, black-speckled, 3-4, mashed. "
    "Plus 1 tsp baking soda, 1 tsp vanilla, pinch of salt."
)

METHOD = (
    "Method: Heat oven to 325\u00b0F (165\u00b0C). Grease and line a 9x5-inch "
    "(23x13 cm) loaf pan. Cream butter and sugar until pale and fluffy, "
    "about 4 min. Beat in eggs one at a time, then banana and vanilla. "
    "Fold in flour, soda and salt until just combined; do not overmix. "
    "Bake 60-70 min until a skewer comes out clean and the top springs "
    "back. Cool 10 min in the pan, then on a rack."
)

VARIATIONS = (
    "Variations: Chocolate swirl - fold cocoa and chocolate chips "
    "through. Walnut-cinnamon streusel - scatter over the top before "
    "baking."
)

TIPS = (
    "Tips: Black-speckled bananas bring the sweetness and deep banana "
    "flavour. Keep butter and eggs at room temp so the batter emulsifies "
    "and rises evenly. Stop mixing once the flour disappears; overbaking "
    "dries it out."
)

CLOSING = "Golden crust, tender moist crumb, deep banana aroma."

SECTIONS = (TITLE, INGREDIENTS, METHOD, VARIATIONS, TIPS, CLOSING)

MIN_CHARS = 1
MAX_CHARS = 1000


def build_recipe() -> str:
    """Assemble the full recipe text from its sections."""
    return "\n\n".join(SECTIONS)


def validate_recipe(text: str) -> None:
    """Enforce the competition length limit before anything is written."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"recipe is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )


def main() -> None:
    recipe = build_recipe()
    validate_recipe(recipe)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe)
    print(f"Wrote /output/entry.txt ({len(recipe)} characters)")


if __name__ == "__main__":
    main()
