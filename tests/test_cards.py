"""The card files themselves."""

import ast
import copy
from pathlib import Path
from typing import Any

import engine
from engine.cards import card_problems, check_variant, condition_field_problems
from events import EVENTS

EVENTS_FOLDER = Path(__file__).parent.parent / "events"


def test_no_field_is_written_twice():
    """Python keeps only the last of two, so the first is silently lost."""

    repeated = []
    for path in EVENTS_FOLDER.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Dict):
                keys = [k.value for k in node.keys if isinstance(k, ast.Constant)]
                repeated += [(path.name, key) for key in set(keys) if keys.count(key) > 1]

    assert not repeated


def test_a_misplaced_condition_is_refused():
    """ "within_days" belongs inside a "happened" entry; beside it, the game crashed."""

    entry = {"event": "heist_the_crew", "within_days": 3}

    assert not condition_field_problems("here", {"happened": [entry]})
    assert condition_field_problems("here", {"happened": [entry], "within_days": 3})


def test_a_variant_must_look_back_at_a_real_option():
    """A misspelt option didn't crash anything: its text was just never shown."""

    def problems(option: str) -> list[str]:
        entry = {"event": "sea_gull_grievance", "option": option}
        variant = {"conditions": {"happened": [entry]}, "success": "You know that gull."}
        return check_variant("here", variant, {})

    assert not problems("chase")
    assert problems("chase_it_off")


def test_a_best_friend_is_only_named_when_there_is_one():
    """With nobody to name, {friend} reads "your best friend", who doesn't exist."""

    def has_friend(conditions: dict[str, Any]) -> bool:
        return "best_friend" in conditions.get("flags", [])

    unguarded = []

    for event in EVENTS:
        if has_friend(event.get("conditions", {})) or "best_friend" in str(event.get("after")):
            continue

        if "{friend}" in event["title"] + event["description"]:
            unguarded.append(event["id"])

        for option in event["options"]:
            if has_friend(option.get("conditions", {})):
                continue

            texts = [option["label"], option.get("description", "")]
            texts += [option[field] for field in engine.OUTCOME_TEXTS.values()]
            texts += [
                str(variant)
                for variant in option.get("text_variants", [])
                if not has_friend(variant["conditions"])
            ]

            if any("{friend}" in text for text in texts):
                unguarded.append(f"{event['id']}: {option['label']}")

    assert not unguarded


def test_an_option_without_a_description_is_refused():
    """The poll shows one under every option: a card without it couldn't be posted."""

    card = copy.deepcopy(next(e for e in engine.EVENTS if not card_problems(e)))

    for description in ("", None):
        card["options"][0]["description"] = description
        assert any("needs a description" in problem for problem in card_problems(card))

    del card["options"][0]["description"]
    assert any("needs a description" in problem for problem in card_problems(card))
