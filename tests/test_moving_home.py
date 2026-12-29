"""Who lives next door, and who the landlord is, end with the old home."""

import database
import engine
from engine.types import Character


def test_moving_home_leaves_the_old_neighbours_behind(character: Character) -> None:
    character["living"] = "shared"

    flags = engine.resolve_sets({"living": "parents"}, character)["flags"]

    assert "-rival_landlord" in flags
    assert "-rival_neighbour" in flags
    assert "-ex_neighbour" in flags


def test_staying_put_keeps_the_neighbours(character: Character) -> None:
    character["living"] = "shared"

    assert "flags" not in engine.resolve_sets({"living": "shared"}, character)
    assert "flags" not in engine.resolve_sets({"money": 5}, character)


def test_a_move_can_bring_a_new_neighbour(character: Character) -> None:
    character["living"] = "shared"
    sets = {"living": "own_place", "flags": ["rival_neighbour"]}

    flags = engine.resolve_sets(sets, character)["flags"]

    assert "rival_neighbour" in flags
    assert "-rival_neighbour" not in flags


def test_the_landlord_is_gone_after_moving_back_in_with_the_parents(character: Character) -> None:
    database.set_character(living="shared", flags=["rival_landlord", "item_gym"])
    before = database.get_character()
    sets = engine.resolve_sets({"living": "parents"}, before)

    flags = engine.apply_flag_changes(before["flags"], sets["flags"])

    assert "rival_landlord" not in flags
    assert "item_gym" in flags
