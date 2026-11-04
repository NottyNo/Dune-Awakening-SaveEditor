from __future__ import annotations

import argparse
from pathlib import Path

from dune_save_editor.research import research_catalog_from_fmodel, write_research_catalog


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the Research tree catalog")
    parser.add_argument("tech", type=Path, help="Exported Systems/TechKnowledge/Data folder")
    parser.add_argument(
        "--output", type=Path, default=Path("src/dune_save_editor/data/research_catalog.json")
    )
    args = parser.parse_args()
    nodes = research_catalog_from_fmodel(args.tech)
    write_research_catalog(nodes, args.output)
    print(f"Wrote {len(nodes):,} research nodes to {args.output}")


if __name__ == "__main__":
    main()
