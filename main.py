"""Write the original perfume recipe as deterministic UTF-8 text."""

import os
from pathlib import Path


ENTRY = (
    "Black Opium-inspired eau de parfum, 50 g (about 60 ml)\n"
    "Buy each material as a ready-made 20% dilution in perfumer's alcohol, sold for skin use.\n"
    "Top: pear accord 4 g, pink pepper oil 3 g, orange blossom absolute 3 g.\n"
    "Heart: coffee absolute 7 g, jasmine absolute 4 g.\n"
    "Base: vanilla absolute 9 g, patchouli oil 4 g, Virginia cedarwood oil 3 g.\n"
    "Then perfumer's alcohol (95% ethanol) 13 g. About 15% aromatics.\n"
    "1. Set a clean, dry 100 ml glass bottle on a kitchen scale; tare before each addition.\n"
    "2. Weigh in the dilutions, then the alcohol. Cap and swirl 30 seconds.\n"
    "3. Macerate 4 weeks in a cool, dark cupboard, swirling twice a week.\n"
    "4. Chill 24 hours, pour through an unbleached coffee filter into a spray bottle.\n"
    "Safety: work away from flames; do not ingest; keep from children. Patch-test one spray on the inner arm, "
    "wait 48 hours, and do not wear it if redness or itching appears."
)


def output_path() -> Path:
    """Return entry.txt under OUTPUT_DIR, defaulting to /output."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    """Validate the recipe and write its exact UTF-8 bytes."""
    if not ENTRY.strip():
        raise ValueError("Recipe text must not be empty or whitespace-only.")
    if len(ENTRY) > 1000:
        raise ValueError(f"Recipe text exceeds 1000 characters: {len(ENTRY)}.")
    if ENTRY.endswith(("\n", "\r")):
        raise ValueError("Recipe text must not end with a newline.")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

