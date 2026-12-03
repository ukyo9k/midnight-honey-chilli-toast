#!/usr/bin/env python3
"""Midnight Honey-Chilli Toast — entry for The Midnight Toast Recipe Contest.

Writes the recipe to <output dir>/entry.txt, byte-exact, with no trailing
newline. Python 3.13, standard library only, no network access.
"""

import hashlib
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

# The entry is assembled from its parts so the layout is explicit: the
# title, a blank line, then the body. Joining with "\n" reproduces the
# original "TITLE + '\n\n' + BODY" layout exactly.
PARTS = [TITLE, "", BODY]

# Guard values for the byte-exact entry the contest expects: 488 UTF-8
# bytes, no trailing newline. If the text ever drifts, fail loudly
# instead of writing a wrong entry.
EXPECTED_LENGTH = 488
EXPECTED_SHA256 = (
    "cad969929c160e57739ec0aeaae97254ca0fb885959c2397d7c96ecb560d40ef"
)


def build_entry() -> str:
    """Assemble the entry text from its parts."""
    text = "\n".join(PARTS)
    if not text or text.endswith("\n"):
        raise ValueError("entry must be non-empty with no trailing newline")
    return text


def validate(data: bytes) -> None:
    """Check the encoded entry against the expected byte-exact output."""
    if len(data) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry is {len(data)} bytes, expected {EXPECTED_LENGTH}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry sha256 mismatch: {digest}")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = build_entry().encode("utf-8")
    validate(data)
    with open(path, "wb") as fh:
        fh.write(data)
    print(f"wrote {path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
