"""
Mutations a card adds: "mut_random" becomes one the character doesn't
have yet, and forms that can't mutate (frogs, zombies) get none.
"""

import engine
from engine.types import Character


def a_mutation() -> str:
    return next(iter(engine.MUTATIONS))


def test_a_card_flag_list_splits_into_new_mutations_and_the_rest() -> None:
    gills = a_mutation()
    changes = ["famous", engine.RANDOM_MUTATION, f"-{gills}", gills]

    new_mutations, other_changes = engine.split_new_mutations(changes)

    assert new_mutations == [engine.RANDOM_MUTATION, gills]
    assert other_changes == ["famous", f"-{gills}"]


def test_a_random_mutation_is_one_they_dont_have(character: Character) -> None:
    owned = a_mutation()
    character["flags"] = [owned]

    resolved = engine.resolve_random_mutations([engine.RANDOM_MUTATION], character)

    assert len(resolved) == 1
    assert resolved[0] in engine.MUTATIONS
    assert resolved[0] != owned


def test_a_random_mutation_is_dropped_when_they_have_them_all(character: Character) -> None:
    character["flags"] = list(engine.MUTATIONS)

    assert engine.resolve_random_mutations([engine.RANDOM_MUTATION], character) == []


def test_a_frog_gets_no_new_mutations(character: Character) -> None:
    character["form"] = "frog"

    assert engine.resolve_random_mutations([engine.RANDOM_MUTATION, a_mutation()], character) == []
