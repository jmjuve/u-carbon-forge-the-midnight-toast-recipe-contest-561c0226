"""Midnight Toast entry: writes one toast recipe to /output/entry.txt.

Honours MAKEFUN_OUTPUT_DIR when set, otherwise writes to /output.
The recipe is a fixed string so every run is byte-identical.
"""

import os

RECIPE = (
    "Midnight Honey-Chilli Cheese Toast\n"
    "\n"
    "Toast 1 thick slice of white bread until golden and crisp. "
    "Spread with 1 tbsp soft butter, then pile on 2 tbsp grated cheddar. "
    "Drizzle 1 tsp honey over the top and scatter a pinch of chilli flakes. "
    "Grill for 2 minutes until the cheese bubbles and the honey turns amber "
    "at the edges. Bite in at once: shattering crunch, molten salty-sweet "
    "cheese, and a slow warm chilli glow."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
