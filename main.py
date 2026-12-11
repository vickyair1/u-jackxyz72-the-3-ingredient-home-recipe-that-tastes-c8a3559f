"""The 3-Ingredient Home Recipe That Tastes Expensive — entry program.

Writes one recipe line (158 characters) to /output/entry.txt: shell-on
shrimp seared in foaming butter with sliced garlic added for the last
30 seconds. Three ingredients, exact amounts, exact timings.
"""

import os

LINE = (
    "500g shell-on shrimp, 50g butter, 3 garlic cloves: dry them, "
    "sear 90s/side in foaming butter, sliced garlic last 30s \u2014 "
    "snap, shells to suck, $35 bistro plate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
