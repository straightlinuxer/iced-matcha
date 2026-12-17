"""Write the iced matcha latte recipe to /output/entry.txt."""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = """Iced Matcha Latte

2 g ceremonial matcha
60 g water at 80 C
120 g cold milk
15 g simple syrup
Ice to fill a tall glass

1. Sift the matcha into a bowl.
2. Pour in the 80 C water.
3. Whisk briskly in M motions 20 seconds until frothy.
4. Fill the glass with ice, pour the milk over it, stir in the syrup.
5. Pour the matcha slowly over the back of a spoon so it layers green over white.

Tip: 80 C is the ceiling \u2014 hotter scorches matcha bitter, cooler never froths.
"""


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
