from __future__ import annotations

import json
import re
from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from importlib.resources import files
from pathlib import Path
from typing import Any

UNLOCKABLE_CATALOG_FORMAT_VERSION = 2
BUILDING_SET_STORAGE = "learned_building_set"
BUILDABLE_PIECE_STORAGE = "new_buildable_piece"


@dataclass(frozen=True, slots=True)
class Unlockable:
    key: str
    display_name: str
    kind: str
    target_id: str
    object_path: str
    action_types: tuple[int, ...]
    storage: str | None
    catalog_template_id: str | None
    grant_template_id: str | None
    source_names: tuple[str, ...]
    reward_ids: tuple[str, ...]

    @property
    def source_summary(self) -> str:
        return ", ".join(self.source_names)


def unlockable_cache_state(
    unlockable: Unlockable,
    *,
    save_loaded: bool,
    cache_available: bool,
    cached_targets: set[tuple[str, str]],
) -> str:
    """Describe account-cache presence without claiming a local entitlement grant."""

    if unlockable.storage is None:
        return "Account-managed"
    if not save_loaded:
        return "Open save"
    if not cache_available:
        return "Unavailable in save"
    if (unlockable.storage, unlockable.target_id) in cached_targets:
        return "Present in account cache"
    return "Account-managed"


def _localized_text(value: Any) -> str:
    if not isinstance(value, dict):
        return ""
    for key in ("LocalizedString", "SourceString", "Key"):
        text = value.get(key)
        if isinstance(text, str) and text:
            return text
    return ""


def _referenced_asset(value: Any) -> tuple[str, str]:
    if not isinstance(value, dict):
        return "", ""
    object_path = str(value.get("ObjectPath") or "")
    object_name = str(value.get("ObjectName") or "")
    match = re.search(r"'([^']+)'$", object_name)
    if match:
        return match.group(1), object_path
    if object_path:
        return object_path.rsplit("/", 1)[-1].split(".", 1)[0], object_path
    return "", ""


def _humanize_identifier(value: str) -> str:
    cleaned = re.sub(r"^(?:DA_|MTX_)", "", value)
    cleaned = re.sub(
        r"_(?:MeshVariant|Variant|Patent|Placeable)$", "", cleaned, flags=re.IGNORECASE
    )
    cleaned = cleaned.replace("_", " ")
    cleaned = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", cleaned)
    return " ".join(cleaned.split()) or value


def _item_name_map(item_catalog: Path | None) -> dict[str, tuple[str, str]]:
    if item_catalog is None or not item_catalog.exists():
        return {}
    payload = json.loads(item_catalog.read_text(encoding="utf-8"))
    return {
        str(item["template_id"]).casefold(): (
            str(item["template_id"]),
            str(item.get("display_name") or item["template_id"]),
        )
        for item in payload.get("items", [])
        if isinstance(item, dict) and item.get("template_id")
    }


def _building_grant_ids(path: Path | None) -> set[str]:
    if path is None or not path.exists():
        return set()
    payload = json.loads(path.read_text(encoding="utf-8-sig"))
    if isinstance(payload, list) and len(payload) == 1:
        payload = payload[0]
    rows = payload.get("Rows", {}) if isinstance(payload, dict) else {}
    result = set()
    for template_id, row in rows.items():
        if not isinstance(row, dict):
            continue
        action = row.get("ActionsClass")
        action_name = action.get("ObjectName") if isinstance(action, dict) else None
        static_data = row.get("StaticData", {})
        enabled = static_data.get("bIsEnabled", True) if isinstance(static_data, dict) else True
        if (
            action_name == "Class'GameItemActionLearnBuildingSet'"
            and enabled
            and not row.get("bIsDeprecated", False)
        ):
            result.add(str(template_id))
    return result


def _action_details(export: dict[str, Any]) -> tuple[str, str, str, int | None] | None:
    action_type = export.get("Type")
    properties = export.get("Properties", {})
    raw_action_type = properties.get("m_ActionType")
    parsed_action_type = int(raw_action_type) if isinstance(raw_action_type, (int, float)) else None
    if action_type == "DunePlayerRewardsActionBuildingSet":
        target = properties.get("m_BuildableUnlockableSet", {})
        target_id = str(target.get("Name") or "") if isinstance(target, dict) else ""
        return "Building Set", target_id, "", parsed_action_type
    if action_type == "DunePlayerRewardsActionCustomization":
        target_id, object_path = _referenced_asset(properties.get("m_CustomizationData"))
        return "Customization", target_id, object_path, parsed_action_type
    if action_type == "DunePlayerRewardsActionEmote":
        target = properties.get("m_EmoteTableRow", {})
        target_id = str(target.get("RowName") or "") if isinstance(target, dict) else ""
        return "Emote", target_id, "", parsed_action_type
    if action_type == "DunePlayerRewardsActionTechTreeEntry":
        target_id, object_path = _referenced_asset(properties.get("m_TechTreeEntry"))
        return "Tech Tree", target_id, object_path, parsed_action_type
    if action_type == "DunePlayerRewardsActionGameplayTag":
        target = properties.get("m_GameplayTag", {})
        target_id = str(target.get("TagName") or "") if isinstance(target, dict) else ""
        return "Gameplay Tag", target_id, "", parsed_action_type
    return None


def unlockable_catalog_from_fmodel(
    source: Path | str,
    item_catalog: Path | str | None = None,
    building_item_table: Path | str | None = None,
) -> list[Unlockable]:
    """Build a deduplicated reward-action catalog from FModel JSON exports."""

    root = Path(source)
    item_names = _item_name_map(Path(item_catalog) if item_catalog else None)
    if building_item_table is None:
        inferred = root.parent.parent / "Items" / "BaseItems" / "DT_BaseItems_BuildingSets.json"
        building_item_table = inferred if inferred.exists() else None
    grant_ids = _building_grant_ids(Path(building_item_table) if building_item_table else None)
    grouped: dict[tuple[str, str], dict[str, Any]] = {}
    for path in sorted(root.rglob("*.json")):
        exports = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(exports, list):
            continue
        package = next(
            (
                export
                for export in exports
                if export.get("Type") == "DunePlayerRewardsActionsDataAsset"
            ),
            None,
        )
        if package is None:
            continue
        package_properties = package.get("Properties", {})
        package_name = _localized_text(package_properties.get("m_DisplayName")) or str(
            package.get("Name") or path.stem
        )
        reward_ids = tuple(
            str(value)
            for value in package_properties.get("m_FlsRewardIds", ())
            if isinstance(value, str) and value
        )
        action_count = sum(_action_details(export) is not None for export in exports)
        for export in exports:
            details = _action_details(export)
            if details is None:
                continue
            kind, target_id, object_path, action_type = details
            if not target_id:
                continue
            candidate = target_id.removeprefix("DA_") if kind == "Customization" else target_id
            catalog_match = item_names.get(candidate.casefold())
            catalog_template_id = catalog_match[0] if catalog_match else None
            display_name = catalog_match[1] if catalog_match else _humanize_identifier(target_id)
            if "\ufffd" in display_name:
                display_name = package_name.split(": ", 1)[-1]
            elif action_count == 1 and ": " in package_name:
                display_name = package_name.split(": ", 1)[-1]
            storage = None
            if kind == "Building Set":
                storage = (
                    BUILDABLE_PIECE_STORAGE
                    if action_type == 2 and target_id.casefold().endswith("_placeable")
                    else BUILDING_SET_STORAGE
                )
            key = (kind, target_id.casefold())
            record = grouped.setdefault(
                key,
                {
                    "key": f"{kind}:{target_id}",
                    "display_name": display_name,
                    "kind": kind,
                    "target_id": target_id,
                    "object_path": object_path,
                    "action_types": set(),
                    "storage": storage,
                    "catalog_template_id": catalog_template_id,
                    "grant_template_id": target_id if target_id in grant_ids else None,
                    "source_names": set(),
                    "reward_ids": set(),
                },
            )
            if action_type is not None:
                record["action_types"].add(action_type)
            record["source_names"].add(package_name)
            record["reward_ids"].update(reward_ids)

    return [
        Unlockable(
            **{
                **record,
                "action_types": tuple(sorted(record["action_types"])),
                "source_names": tuple(sorted(record["source_names"], key=str.casefold)),
                "reward_ids": tuple(sorted(record["reward_ids"], key=str.casefold)),
            }
        )
        for record in sorted(
            grouped.values(),
            key=lambda value: (value["kind"].casefold(), value["display_name"].casefold()),
        )
    ]


def write_unlockable_catalog(unlockables: list[Unlockable], destination: Path | str) -> None:
    payload = {
        "format_version": UNLOCKABLE_CATALOG_FORMAT_VERSION,
        "unlockables": [asdict(unlockable) for unlockable in unlockables],
    }
    Path(destination).write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )


def load_unlockable_catalog(path: Path | str | None = None) -> tuple[Unlockable, ...]:
    source = (
        Path(path)
        if path
        else Path(str(files("dune_save_editor.data") / "unlockable_catalog.json"))
    )
    payload = json.loads(source.read_text(encoding="utf-8"))
    if payload.get("format_version") != UNLOCKABLE_CATALOG_FORMAT_VERSION:
        raise ValueError("Unsupported unlockable catalog format")
    return tuple(
        Unlockable(
            **{
                **record,
                "action_types": tuple(record.get("action_types", ())),
                "source_names": tuple(record.get("source_names", ())),
                "reward_ids": tuple(record.get("reward_ids", ())),
            }
        )
        for record in payload.get("unlockables", ())
    )


def categorize_catalog_items(
    items: tuple[Any, ...], unlockables: tuple[Unlockable, ...]
) -> tuple[Any, ...]:
    """Move reward-backed item rows into the dedicated Unlockables category."""

    template_ids = {
        unlockable.catalog_template_id.casefold()
        for unlockable in unlockables
        if unlockable.catalog_template_id
    }
    return tuple(
        replace(item, category_name="Unlockables", quality_levels=())
        if item.template_id.casefold() in template_ids
        else item
        for item in items
    )


def unlockable_catalog_template_map(
    unlockables: tuple[Unlockable, ...],
) -> dict[str, tuple[Unlockable, ...]]:
    grouped: defaultdict[str, list[Unlockable]] = defaultdict(list)
    for unlockable in unlockables:
        if unlockable.catalog_template_id:
            grouped[unlockable.catalog_template_id.casefold()].append(unlockable)
    return {key: tuple(values) for key, values in grouped.items()}
