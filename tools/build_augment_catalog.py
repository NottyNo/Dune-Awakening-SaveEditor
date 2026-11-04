from __future__ import annotations

import argparse
from pathlib import Path

from dune_save_editor.loadouts import augment_catalog_from_fmodel, write_augment_catalog


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the augment compatibility catalog")
    parser.add_argument("items", type=Path, help="Exported Systems/Items directory")
    parser.add_argument(
        "--output", type=Path, default=Path("src/dune_save_editor/data/augment_catalog.json")
    )
    args = parser.parse_args()
    catalog = augment_catalog_from_fmodel(args.items)
    write_augment_catalog(catalog, args.output)
    print(f"Wrote {len(catalog):,} augments to {args.output}")


if __name__ == "__main__":
    main()
