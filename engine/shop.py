"""
The shop: instead of waiting for a shopping event, players open the shop
(/shop on Discord, "shop" in the playtester) and vote on one thing to
buy. It's only bought if more than half of the votes agree.

Cards marked "shop": True are the shop's shelves: they're never drawn as
the day's event, and each of their options is an item on sale. Buying
rolls the dice like any option (the roll decides how well it goes), but
it doesn't use up a day.
"""

import database
from events import EVENTS

from .data.constants import SHOP_LEAVE, SHOP_MAJORITY, SHOP_TITLE
from .effects import apply_flag_changes
from .names import personalise
from .options import option_blockers, unmet_conditions
from .rolls import resolve_option, vote_modifiers
from .stages import fits_form


def shop_shelves():
    """The cards whose options are sold in the shop."""

    return [event for event in EVENTS if event.get("shop")]


def shelf_items(character):
    """
    Every item on the shelves this character's shop could show, with an
    "item_key" ("<card id>:<option number>") that finds it again.
    """

    items = []

    for card in shop_shelves():
        if not fits_form(card, character) or unmet_conditions(card.get("conditions"), character):
            continue

        shown = personalise(card, character)

        for index, option in enumerate(shown["options"]):
            items.append({**option, "item_key": f"{card['id']}:{index}"})

    return items


def shop_items(character):
    """The items the character can buy right now (affordable, not owned yet)."""

    return [item for item in shelf_items(character) if not option_blockers(item, character)]


def shop_options(character, keys=None):
    """
    The shop poll's choices: the items on sale, then "Buy nothing".

    keys are the item_keys saved when a poll opened: the poll then keeps
    exactly those items, in that order, so the vote letters don't move
    if the money changes while it's open.
    """

    if keys is None:
        items = shop_items(character)
    else:
        by_key = {item["item_key"]: item for item in shelf_items(character)}
        items = [by_key[key] for key in keys if key in by_key]

    return [*items, SHOP_LEAVE]


def shop_winner(votes):
    """
    The choice more than SHOP_MAJORITY of the votes picked, or None when
    nothing has a majority (or nobody voted).
    """

    total = sum(votes.values())

    for index, count in votes.items():
        if total and count > total * SHOP_MAJORITY:
            return index

    return None


def buy_item(item, votes=None, winner=None, roll=None):
    """
    Buy an item the community picked and save it: the price, the roll's
    effects and the item's flag. The day doesn't move on.

    votes is {choice index: count} from the shop poll and winner the
    picked index (leave both out for an offline pick). report["blocked"]
    lists why it couldn't be bought (no longer affordable, already owned);
    nothing changes then.
    """

    before = database.get_character()

    report = {
        "item": item,
        "before": before,
        "blocked": option_blockers(item, before),
        "result": None,
        "flag_changes": [],
        "votes": votes,
        "voters": sum(votes.values()) if votes else None,
    }

    if report["blocked"]:
        report["after"] = before
        return report

    extra = vote_modifiers(votes, winner, before["vote_streak"]) if votes else []
    result = resolve_option(item, before, roll=roll, extra_modifiers=extra)

    database.update_character(result["effects"])

    if result["sets"]:
        database.set_character(**result["sets"])

    if result["flag_changes"]:
        database.set_character(
            flags=apply_flag_changes(database.get_character()["flags"], result["flag_changes"])
        )

    database.save_history(
        before["day"],
        item["event_id"],
        SHOP_TITLE,
        item["label"],
        (votes or {}).get(winner, 1),
        result["roll"],
        result["outcome"],
        voters=report["voters"],
        age=before["age"],
    )

    report["result"] = result
    report["flag_changes"] = result["flag_changes"]
    report["after"] = database.get_character()

    return report
