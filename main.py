#!/usr/bin/env python3
"""Cold brew concentrate formula.

The grader runs this entrypoint in an offline sandbox and reads the single
text it writes to /output/entry.txt. The text is one home cold brew
concentrate recipe for a brewer with a kitchen scale, a jar, a filter and
basic tools: exact grams of coffee and water, a grind cue, a steep time, a
dilution ratio and one pro secret against bitterness, in plain English and
under make.fun's 180 character cap.
"""

import os

MAX_CHARS = 180

# One recipe, built as named parts so every required element is explicit:
# coffee grams, water grams (the 1:6 concentrate ratio), grind cue,
# steep time, dilution ratio and the bitterness secret.
COFFEE_G = 100
WATER_G = 600
STEEP_H = 16
DILUTE = "1:2"
GRIND = "coarse"
SECRET = "16h not 24h; longer pulls bitterness"


def recipe() -> str:
    """Compose the recipe line and keep it inside the character cap."""
    text = (
        f"Cold brew concentrate: {COFFEE_G}g {GRIND} coffee + {WATER_G}g cold "
        f"water (1:6), stir. Steep {STEEP_H}h, paper-filter, never squeeze. "
        f"Dilute {DILUTE} over ice. Secret: {SECRET}."
    )
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, over the {MAX_CHARS} cap")
    return text


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe())


if __name__ == "__main__":
    main()
