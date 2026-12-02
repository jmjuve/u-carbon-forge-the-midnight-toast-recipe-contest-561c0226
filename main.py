"""Midnight Honey-Chilli Cheese Toast -- entry writer.

Builds the recipe from named parts (title, base, spread, finish, grill,
bite) and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

TITLE = "Midnight Honey-Chilli Cheese Toast"

BASE = "Toast 1 thick slice of white bread until golden and crisp."
SPREAD = "Spread with 1 tbsp soft butter, then pile on 2 tbsp grated cheddar."
FINISH = "Drizzle 1 tsp honey over the top and scatter a pinch of chilli flakes."
GRILL = "Grill for 2 minutes until the cheese bubbles and the honey turns amber at the edges."
BITE = "Bite in at once: shattering crunch, molten salty-sweet cheese, and a slow warm chilli glow."

STEPS = (BASE, SPREAD, FINISH, GRILL, BITE)


def build_entry() -> str:
    """Assemble the title and the steps into the final entry text."""
    body = " ".join(STEPS)
    return TITLE + "\n\n" + body


def check_entry() -> int:
    """Dry-run validation: build the entry and check it, writing nothing."""
    text = build_entry()
    if not text.strip():
        print("check failed: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 600:
        print(f"check failed: entry is {len(text)} chars, over the 600 cap", file=sys.stderr)
        return 1
    print(f"check ok: {len(text)} chars")
    return 0


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--check" in args:
        return check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(build_entry())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
