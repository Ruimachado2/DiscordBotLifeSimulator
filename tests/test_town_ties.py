import database
import engine
from engine.types import Character


def test_ties_fill_cards_and_open_them(character: Character) -> None:
    rule = {"town": {"feud": {"min": 1}}}
    assert not engine.meets_conditions(rule, character)

    database.set_town_tie("baker", "postie", "feud", 1)

    assert engine.meets_conditions(rule, character)
    assert engine.town_values()["feud_a"] == engine.CAST["baker"]["name"]
