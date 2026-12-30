import engine
from engine.types import Character


def test_first_day_draws_the_storyteller(character: Character) -> None:
    character["day"] = 1

    assert engine.choose_event(character)["id"] == engine.STORYTELLER_CARD


def test_gentle_means_less_trouble_and_slow_burn_grows(character: Character) -> None:
    character["flags"] = ["teller_gentle"]
    assert engine.trouble_factor(character) < 1

    character["flags"] = ["teller_slow_burn"]
    character["age"] = 16
    young = engine.trouble_factor(character)
    character["age"] = 70

    assert engine.trouble_factor(character) > young
