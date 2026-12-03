#!/usr/bin/env python3
"""Midnight Honey-Chilli Toast — entry for The Midnight Toast Recipe Contest.

Writes the recipe to <output dir>/entry.txt, byte-exact, with no trailing
newline. Python 3.13, standard library only, no network access.
"""

import os
import sys

TITLE = "Midnight Honey-Chilli Toast"

BODY = (
    "Toast 1 thick slice of white bread until deeply golden and crisp at the "
    "edges. While it is still hot, spread 1 tbsp salted butter over the top "
    "and let it melt into every crumb. Drizzle 1 tbsp runny honey in slow "
    "ribbons, then scatter a pinch of chilli flakes and a pinch of flaky sea "
    "salt. The butter turns silky, the honey goes warm and sticky, and the "
    "chilli adds a gentle late-night heat. Eat it straight off the board, "
    "while the edges are still crackling."
)

RECIPE = TITLE + "\n\n" + BODY


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = RECIPE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    print(f"wrote {path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
