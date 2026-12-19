"""Write the original perfume recipe as deterministic UTF-8 text."""

import os
from pathlib import Path


ENTRY = (
    "Black Opium-inspired light perfume\n"
    "Buy ready-made 10% by-weight dilutions in perfumer's ethanol of each scent material below (not neat). Choose skin-use materials; check supplier leave-on limits for this formula.\n"
    "Weigh these diluted materials: vanilla absolute 4g, black coffee absolute 3g, jasmine absolute 2g, orange blossom absolute 1g, pear accord 2g, pink pepper essential oil 1g, patchouli essential oil 1g, cedarwood essential oil 1g. Add 35g perfumer's alcohol (95-96% ethanol). Total 50g, about 60ml, with 3% aromatic material.\n"
    "Use a 1g kitchen scale: tare a clean, dry 100ml glass bottle before each addition. Add alcohol, then dilutions; cap and swirl. Macerate capped in a cool, dark place 3 weeks; swirl daily. Let settle 48h, then decant clear perfume.\n"
    "Keep away from flames/heat; do not ingest. Patch-test one drop of finished perfume on inner arm; wait 48h before wear. Rinse off and stop if red or itchy; a clear test cannot rule out allergy."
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

