from dune_save_editor.specialization import Perk, load_specialization_catalog, total_bonuses


def test_bundled_catalog_matches_game_data():
    tracks = load_specialization_catalog()
    assert set(tracks) == {"Combat", "Crafting", "Exploration", "Gathering", "Sabotage"}
    combat = tracks["Combat"]
    assert combat.max_level == 100 and combat.xp_for_level(100) == 44182
    assert combat.level_for_xp(44182) == 100 and combat.level_for_xp(99) == 0
    assert combat.level_for_xp(100) == 1
    assert sum(len(t.perks) for t in tracks.values()) == 235


def test_passive_curve_interpolates_linearly():
    combat = load_specialization_catalog()["Combat"]
    assert combat.passives[0].value_at(0) == 0
    assert abs(combat.passives[0].value_at(50) - 0.5) < 1e-9


def test_total_bonuses_sums_by_label():
    perks = [
        Perk("a", 1, 1, ("+5% Headshot Damage", "+3 Skill Points")),
        Perk("b", 2, 1, ("+2.5% Headshot Damage", "+3 Skill Points")),
        Perk("c", 3, 1, ("Combatant's Helm Variant",)),
    ]
    assert total_bonuses(perks) == [
        "+7.5% Headshot Damage",
        "+6 Skill Points",
        "Combatant's Helm Variant",
    ]
