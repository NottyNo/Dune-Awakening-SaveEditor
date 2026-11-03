import json

from dune_save_editor.catalog import CatalogItem, load_catalog
from dune_save_editor.unlockables import (
    BUILDABLE_PIECE_STORAGE,
    BUILDING_SET_STORAGE,
    categorize_catalog_items,
    load_unlockable_catalog,
    unlockable_cache_state,
    unlockable_catalog_from_fmodel,
    write_unlockable_catalog,
)


def _reward_package(name, display_name, *actions):
    return [
        *actions,
        {
            "Type": "DunePlayerRewardsActionsDataAsset",
            "Name": name,
            "Properties": {
                "m_DisplayName": {"LocalizedString": display_name},
                "m_FlsRewardIds": [f"Steam:{name}"],
            },
        },
    ]


def test_unlockable_catalog_extracts_and_deduplicates_rewards(tmp_path):
    source = tmp_path / "Rewards"
    source.mkdir()
    building_action = {
        "Type": "DunePlayerRewardsActionBuildingSet",
        "Properties": {"m_BuildableUnlockableSet": {"Name": "MTX_Test_Patent"}},
    }
    placeable_action = {
        "Type": "DunePlayerRewardsActionBuildingSet",
        "Properties": {
            "m_BuildableUnlockableSet": {"Name": "MTX_Test_Placeable"},
            "m_ActionType": 2,
        },
    }
    customization_action = {
        "Type": "DunePlayerRewardsActionCustomization",
        "Properties": {
            "m_CustomizationData": {
                "ObjectName": "CustomizationVariantData'DA_MTX_Test_Variant'",
                "ObjectPath": "/Game/DA_MTX_Test_Variant.0",
            }
        },
    }
    (source / "one.json").write_text(
        json.dumps(
            _reward_package(
                "DA_Reward_One",
                "Reward One",
                building_action,
                placeable_action,
                customization_action,
            )
        ),
        encoding="utf-8",
    )
    (source / "two.json").write_text(
        json.dumps(_reward_package("DA_Reward_Two", "Reward Two", building_action)),
        encoding="utf-8",
    )
    item_catalog = tmp_path / "items.json"
    item_catalog.write_text(
        json.dumps(
            {
                "items": [
                    {"template_id": "MTX_Test_Patent", "display_name": "Test Building Set"},
                    {"template_id": "MTX_Test_Variant", "display_name": "Test Skin"},
                ]
            }
        ),
        encoding="utf-8",
    )
    building_item_table = tmp_path / "DT_BaseItems_BuildingSets.json"
    building_item_table.write_text(
        json.dumps(
            {
                "Rows": {
                    "MTX_Test_Patent": {
                        "ActionsClass": {"ObjectName": "Class'GameItemActionLearnBuildingSet'"},
                        "StaticData": {"bIsEnabled": True},
                        "bIsDeprecated": False,
                    }
                }
            }
        ),
        encoding="utf-8",
    )

    unlockables = unlockable_catalog_from_fmodel(
        source,
        item_catalog,
        building_item_table,
    )
    assert len(unlockables) == 3
    by_target = {unlockable.target_id: unlockable for unlockable in unlockables}
    assert by_target["MTX_Test_Patent"].storage == BUILDING_SET_STORAGE
    assert by_target["MTX_Test_Patent"].display_name == "Test Building Set"
    assert by_target["MTX_Test_Patent"].source_names == ("Reward One", "Reward Two")
    assert by_target["MTX_Test_Patent"].grant_template_id == "MTX_Test_Patent"
    assert by_target["MTX_Test_Placeable"].storage == BUILDABLE_PIECE_STORAGE
    assert by_target["MTX_Test_Placeable"].grant_template_id is None
    assert by_target["DA_MTX_Test_Variant"].storage is None
    assert by_target["DA_MTX_Test_Variant"].catalog_template_id == "MTX_Test_Variant"
    building = by_target["MTX_Test_Patent"]
    assert (
        unlockable_cache_state(
            building,
            save_loaded=True,
            cache_available=True,
            cached_targets={(BUILDING_SET_STORAGE, building.target_id)},
        )
        == "Present in account cache"
    )
    assert (
        unlockable_cache_state(
            building,
            save_loaded=True,
            cache_available=True,
            cached_targets=set(),
        )
        == "Account-managed"
    )

    output = tmp_path / "unlockables.json"
    write_unlockable_catalog(unlockables, output)
    assert load_unlockable_catalog(output) == tuple(unlockables)


def test_categorize_catalog_items_moves_only_reward_backed_rows(tmp_path):
    items = (
        CatalogItem("MTX_Test", "Reward", "", 1, 0, 1, (), True, False),
        CatalogItem("Spice", "Spice", "", 100, 0, 1, (), True, False),
    )
    unlockable_data = {
        "format_version": 2,
        "unlockables": [
            {
                "key": "Building Set:MTX_Test",
                "display_name": "Reward",
                "kind": "Building Set",
                "target_id": "MTX_Test",
                "object_path": "",
                "action_types": [],
                "storage": BUILDING_SET_STORAGE,
                "catalog_template_id": "MTX_Test",
                "grant_template_id": "MTX_Test",
                "source_names": ["Test Reward"],
                "reward_ids": [],
            }
        ],
    }
    path = tmp_path / "unlockables.json"
    path.write_text(json.dumps(unlockable_data), encoding="utf-8")
    unlockables = load_unlockable_catalog(path)

    categorized = categorize_catalog_items(items, unlockables)
    assert categorized[0].category == "Unlockables"
    assert categorized[1].category != "Unlockables"


def test_bundled_learn_tokens_resolve_to_catalog_items():
    unlockables = load_unlockable_catalog()
    catalog_ids = {item.template_id.casefold() for item in load_catalog()}
    grant_ids = {
        unlockable.grant_template_id for unlockable in unlockables if unlockable.grant_template_id
    }

    assert len(grant_ids) == 121
    assert "MTX_Neut_Miniature_Transport_Patent" in grant_ids
    assert all(template_id.casefold() in catalog_ids for template_id in grant_ids)
