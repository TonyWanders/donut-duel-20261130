#!/usr/bin/env python3
"""Write one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt.

Deterministic: no network, no clock, no randomness. The recipe is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, and enforces the
competition gate: 1 to 1000 characters, not only white space.
"""

import os
import sys
from pathlib import Path

RECIPE = """GOLDEN PILLOW DONUTS

1 kg high-protein flour. Makes 28.

1,000 g high-protein flour, 12 g instant yeast, 100 g sugar, 15 g salt, 2 eggs (100 g), 420 ml milk (40 C), 80 g butter, 2 tsp vanilla.

1. Stir dry ingredients, add eggs, milk and vanilla, mix to a shaggy dough. Rest 20 min.
2. Knead 10 min until smooth, then knead in butter bit by bit, 5 min more, until soft and glossy.
3. Cover; proof 60 to 90 min at 26 to 28 C until doubled.
4. Roll 1.5 cm thick, cut 8 cm rings; proof 30 to 45 min until puffy.
5. Fry at 175 to 180 C, 60 to 90 seconds a side, until deep golden; drain on a rack.

Glazes: Vanilla: whisk 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. Cinnamon sugar: toss hot donuts in 150 g sugar, 2 tsp cinnamon.

Tips: 1. Hold oil at 175 to 180 C; cooler oil makes greasy donuts, hotter burns them raw inside. 2. Never rush the proof; only doubled dough fries light. 3. Fry 3 to 4 at a time; drain on a rack, not paper, so they stay crisp outside and soft inside."""

MIN_CHARS = 1
MAX_CHARS = 1000
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def write_recipe(text: str, path: Path) -> int:
    """Validate the recipe against the competition gate and write it.

    Returns the number of characters written. The gate is 1 to 1000
    characters and the text must not be only white space.
    """
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"recipe is {len(text)} characters, outside the "
            f"{MIN_CHARS} to {MAX_CHARS} gate"
        )
    if not text.strip():
        raise SystemExit("recipe is only white space")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return len(text)


def main() -> None:
    path = resolve_output_path()
    count = write_recipe(RECIPE, path)
    print(f"wrote {count} characters to {path}")


if __name__ == "__main__":
    main()
