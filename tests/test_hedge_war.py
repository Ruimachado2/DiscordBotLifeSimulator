"""The bin war: what was won, lost and carried changes the odds."""

import database
import engine
from engine import hedge_war
from events import EVENTS


def fight(card: str, outcome: str) -> None:
    database.save_history(1, card, card, "Fight", "", 10, outcome)


def claim(character) -> int:
    option = {"event_id": engine.WAR_SUMMIT_CARD, "key": engine.WAR_SUMMIT_CLAIMS[0]}
    return sum(bonus for _, bonus in hedge_war.war_modifiers(option, character))


def test_a_good_war_beats_a_bad_one(character) -> None:
    for card in engine.WAR_BATTLES:
        fight(card, engine.OUTCOME_WORDS["success"][0])
    armed = {**character, "flags": ["battle_hose"]}
    assert claim(armed) == engine.WAR_BONUS_MAX

    engine.new_life()
    for card in engine.WAR_BATTLES:
        fight(card, engine.OUTCOME_WORDS["failure"][0])
    assert claim({**character, "flags": []}) == -engine.WAR_BONUS_MAX


def test_surrender_and_truce_ignore_the_record(character) -> None:
    fight("battle_great_battle", engine.OUTCOME_WORDS["success"][0])

    for key in ("surrender", "propose_a_truce"):
        option = {"event_id": engine.WAR_SUMMIT_CARD, "key": key}
        assert hedge_war.war_modifiers(option, character) == []


def test_weapons_and_claims_name_real_options() -> None:
    cards = {event["id"]: {o["key"] for o in event["options"]} for event in EVENTS}

    for card, key in engine.WAR_WEAPON_HELPS:
        assert key in cards[card]
    assert set(engine.WAR_SUMMIT_CLAIMS) <= cards[engine.WAR_SUMMIT_CARD]
    assert set(engine.WAR_BATTLES) <= set(cards)


def test_the_summit_shows_the_record(character) -> None:
    summit = next(e for e in EVENTS if e["id"] == engine.WAR_SUMMIT_CARD)

    assert "{war_record}" not in engine.personalise_event(summit, character)["description"]
