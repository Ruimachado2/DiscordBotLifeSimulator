"""Partners and children from other peoples."""

import database
import engine
from events import get_event


def play(card_id, label_start):
    card = get_event(card_id)
    option = next(o for o in card["options"] if o["label"].startswith(label_start))
    return engine.resolve_option(option, database.get_character(), roll=18)


def test_asking_someone_out_names_the_partner_and_their_people(character):
    result = play("folk_frog_meet", "Ask")

    assert result["partner_name"] == "Ribbeth"
    assert "partner_frog" in result["flag_changes"] + result["sets"].get("flags", [])


def test_the_kind_of_partner_goes_when_they_do(character):
    database.set_character(partner="single", flags=["partner_frog", "child_frog", "lover_alien"])

    engine.sync_partner()

    assert database.get_character()["flags"] == ["child_frog"]
