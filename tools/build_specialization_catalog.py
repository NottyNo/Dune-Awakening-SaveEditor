from __future__ import annotations

import argparse
from pathlib import Path

from dune_save_editor.specialization import (
    specialization_catalog_from_fmodel,
    write_specialization_catalog,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the specialization catalog")
    parser.add_argument("specialization", type=Path, help="Exported Systems/Specialization folder")
    parser.add_argument(
        "--output", type=Path, default=Path("src/dune_save_editor/data/specialization_catalog.json")
    )
    args = parser.parse_args()
    tracks = specialization_catalog_from_fmodel(args.specialization)
    write_specialization_catalog(tracks, args.output)
    perks = sum(len(t["perks"]) for t in tracks)
    print(f"Wrote {len(tracks)} tracks and {perks} perks to {args.output}")


if __name__ == "__main__":
    main()
