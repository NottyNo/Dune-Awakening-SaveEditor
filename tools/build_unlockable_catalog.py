from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT / "src"))

from dune_save_editor.unlockables import (  # noqa: E402
    unlockable_catalog_from_fmodel,
    write_unlockable_catalog,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the bundled FModel reward catalog")
    parser.add_argument("source", type=Path, help="FModel Systems/Monetization/Data directory")
    parser.add_argument(
        "--item-catalog",
        type=Path,
        default=REPOSITORY_ROOT / "src/dune_save_editor/data/item_catalog.json",
    )
    parser.add_argument(
        "--building-item-table",
        type=Path,
        help="Optional DT_BaseItems_BuildingSets.json override",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=REPOSITORY_ROOT / "src/dune_save_editor/data/unlockable_catalog.json",
    )
    args = parser.parse_args()
    unlockables = unlockable_catalog_from_fmodel(
        args.source,
        args.item_catalog,
        args.building_item_table,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    write_unlockable_catalog(unlockables, args.output)
    print(f"Wrote {len(unlockables):,} unlockables to {args.output}")


if __name__ == "__main__":
    main()
