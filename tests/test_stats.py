import pytest

from dune_save_editor.stats import faction_level_for_reputation, faction_minimum_reputation


@pytest.mark.parametrize(
    ("faction", "amount", "expected_level"),
    (
        ("Atreides", -1, 0),
        ("Atreides", 99, 0),
        ("Atreides", 100, 1),
        ("Atreides", 249, 1),
        ("Atreides", 250, 2),
        ("Atreides", 12_474, 19),
        ("Atreides", 12_475, 20),
        ("Harkonnen", 12_475, 20),
        ("Smuggler", 1_999, 4),
        ("Smuggler", 2_000, 5),
    ),
)
def test_faction_level_thresholds(faction, amount, expected_level):
    assert faction_level_for_reputation(faction, amount) == expected_level


def test_faction_level_selection_uses_minimum_reputation():
    assert faction_minimum_reputation("Atreides", 0) == 0
    assert faction_minimum_reputation("Atreides", 1) == 100
    assert faction_minimum_reputation("Atreides", 20) == 12_475
    assert faction_minimum_reputation("Smuggler", 5) == 2_000
