"""Write one short pantry-rescue recipe card for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = """Peanut noodles
1 pack noodles, 2 tbsp peanut butter, 1 tbsp soy, 1 tsp vinegar, ½ tsp sugar, 3 tbsp hot water
Whisk the sauce in the bowl you'll eat from while the noodles boil. Drain, tip in, toss.
Tip: kettle water loosens peanut butter faster than a pan does."""


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
