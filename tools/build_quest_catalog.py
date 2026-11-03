from __future__ import annotations

import argparse
from pathlib import Path

from dune_save_editor.quests import quest_catalog_from_fmodel, write_quest_catalog


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the bundled quest catalog from FModel JSON")
    parser.add_argument("journey_cards", type=Path, help="Exported JourneyCards directory")
    parser.add_argument(
        "--items",
        type=Path,
        default=Path("src/dune_save_editor/data/item_catalog.json"),
        help="Bundled item catalog used to resolve reward names",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("src/dune_save_editor/data/quest_catalog.json"),
    )
    args = parser.parse_args()
    nodes = quest_catalog_from_fmodel(args.journey_cards, args.items)
    write_quest_catalog(nodes, args.output)
    cards = {node.card_id for node in nodes}
    print(f"Wrote {len(nodes):,} quest nodes from {len(cards):,} quest cards to {args.output}")


if __name__ == "__main__":
    main()
