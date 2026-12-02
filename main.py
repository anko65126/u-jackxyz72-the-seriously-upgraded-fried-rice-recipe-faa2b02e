#!/usr/bin/env python3
"""Write one seriously upgraded fried rice recipe to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The text is inside the contest's 1-1000
character gate. It is a complete recipe from a plain bowl of cooked
rice: exact amounts for sauce, protein, vegetables, egg and aromatics,
steps with times and heat, two variation ideas, and three tips that
keep the grains separate, smoky, and never soggy. The last tip turns
on the cook's own first three attempts, which were soggy and sad.
"""

import os

# Cold day-old rice, a smoking wok, and sauce only once the rice is hot.
# The recipe uses 976 of the 1000 characters, most of the cap, none wasted.
ENTRY = (
    "Start with 2 cups of day-old rice, cold from the fridge. Heat 1 "
    "tablespoon of oil in a wok on high until it smokes, then fry 2 "
    "beaten eggs for 20 seconds and set aside. Add 1 more tablespoon "
    "of oil, 150 g of diced chicken, and fry 3 minutes until browned. "
    "Add 3 minced garlic cloves, 1 tablespoon of grated ginger, and "
    "100 g of diced carrots; fry 2 minutes. Add the rice, 2 "
    "tablespoons of soy sauce, 1 tablespoon of oyster sauce, 1 "
    "teaspoon of sesame oil, and 1 teaspoon of chilli crisp; toss on "
    "high heat for 4 minutes until every grain is coated. Fold in the "
    "egg and 2 chopped spring onions. Variations: swap the chicken for "
    "150 g of prawns and lime, or go vegetarian with 150 g of smoked "
    "tofu and edamame. Tips: use cold day-old rice so the grains stay "
    "separate; keep the wok on high heat and stir no more than once "
    "every 30 seconds, so the rice fries instead of steaming; never "
    "add the sauce before the rice is hot, or it turns soggy and sad, "
    "like my first three attempts."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 1000


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-1000")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single block of text")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
