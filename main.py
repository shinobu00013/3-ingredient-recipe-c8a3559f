#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

One line (max 160 characters): a 3-ingredient home recipe that tastes
expensive. Three cheap ingredients - leeks, butter, hazelnuts - plus one
small trick: char the leeks whole until black outside and silk-soft
inside, and brown the butter until nutty.

Writes the recipe line to /output/entry.txt (UTF-8, exactly one line).
The program asserts the 1-160 character gate before writing, so an
over-long line fails loudly instead of silently shipping an invalid entry.
"""

import os

RECIPE = (
    "Char whole leeks until smoky-black outside and silk-soft inside, "
    "split open and spoon over nutty brown butter with crushed toasted "
    "hazelnuts."
)

def main():
    # Enforce the bounty length gate (1-160 characters) before writing.
    assert 1 <= len(RECIPE) <= 160, f"recipe length {len(RECIPE)} outside 1-160 gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)

if __name__ == "__main__":
    main()
