"""
Menus: votes the players start themselves instead of waiting for an
event. There are three kinds (MENUS in data/constants.py):

    shop      /shop: buy an item (a trait whose flag starts "item_")
    activity  /activity: go to the gym, look for a job, take a course...
    home      /home: move out, rent, buy a house (cards marked "home": True)

Cards marked "shop": True or "activity": True hold a menu's choices:
they're never drawn as the day's event, and each of their options is a
choice. The vote also offers MENUS[kind]["leave"] ("Buy nothing", "Do
nothing"), and a choice only happens if more than half of the votes
picked it. It rolls the dice like any option, but doesn't use up a day.
"""

from typing import Any, cast

import database
from events import EVENTS, get_event

from .cast import apply_cast_changes
from .chains import book_chain_events
from .consequences import record_menu_causes
from .data.constants import (
    HOUSING,
    JOB_FLAG,
    MENUS,
    VOTE_SHARE_TO_PICK_MENU_CHOICE,
)
from .data.home import MAX_MENU_CHOICES, MENUS_TO_SAVE_FOR, SAVINGS_GOAL_JOY
from .dates import flag_omen, omen_modifiers
from .effects import apply_flag_changes, money_cost
from .experiences import apply_experience_changes
from .factions import apply_rep_changes, rep_changes
from .henchperson import sync_henchperson
from .investments import sync_investments
from .marks import note_marks
from .moodlets import sync_moodlets
from .names import name_best_friend, name_partner, personalise_event
from .options import option_blockers, unmet_conditions
from .places import fits_place, moved
from .rolls import resolve_option, vote_modifiers
from .stages import fits_age, fits_form
from .types import Character, Event, MenuReport, Option, VoteCounts
from .wanted import closed_menu


def _marked(event: Event, kind: str) -> bool:
    """Does the card have "shop": True (or another menu kind)? The kind is a variable, so mypy sees a plain dict."""

    return bool(cast(dict[str, Any], event).get(kind))


def menu_of(event: Event) -> str | None:
    """The menu a card belongs to ("shop", "activity"), or None."""

    # A plain loop: this runs for every card on every draw.
    for kind in MENUS:
        if _marked(event, kind):
            return kind

    return None


# Which cards are in which menu never changes, so it's worked out once.
_CARDS_IN_MENU = {kind: [event for event in EVENTS if _marked(event, kind)] for kind in MENUS}


def menu_cards(kind: str) -> list[Event]:
    """The cards whose options make up this menu."""

    return _CARDS_IN_MENU[kind]


def menu_entries(kind: str, character: Character) -> list[Option]:
    """
    Every choice this character's menu could show, available or not,
    with a "choice_key" ("<card id>:<option number>") that finds it again.
    """

    entries: list[Option] = []

    # A hunter can keep the character out (wanted.py: the shopkeeper).
    if closed_menu(kind, character):
        return entries

    for card in menu_cards(kind):
        if (
            not fits_age(card, character["age"])
            or not fits_form(card, character)
            or not fits_place(card, character)
            or unmet_conditions(card.get("conditions"), character)
        ):
            continue

        shown = personalise_event(card, character)

        for index, option in enumerate(shown["options"]):
            entry = option.copy()
            entry["choice_key"] = f"{card['id']}:{index}"
            entries.append(entry)

    return entries


def menu_choices(kind: str, character: Character) -> list[Option]:
    """The choices the character can pick right now (conditions met, affordable)."""

    return [
        entry for entry in menu_entries(kind, character) if not option_blockers(entry, character)
    ]


def price_of(choice: Option, character: Character) -> int:
    """The money needed to buy it: its cost, or more if it asks for savings first."""

    needed = choice.get("conditions", {}).get("money", {})
    floor = needed.get("min", 0) if isinstance(needed, dict) else 0
    return max(money_cost(choice, character), floor)


def _owned(choice: Option, character: Character) -> bool:
    """A thing the character already has (its "not this flag" condition fails)."""

    return any(
        flag.startswith("-") and flag[1:] in character["flags"]
        for flag in choice.get("conditions", {}).get("flags", [])
    )


def _secret(choice: Option) -> bool:
    """Needs somewhere they've never been: not even shown as locked."""

    have = database.get_experiences()
    return any(
        wanted.startswith("been_") and wanted not in have
        for wanted in choice.get("conditions", {}).get("experiences", [])
    )


def _saveable(choice: Option, character: Character) -> bool:
    """Is money the only thing in the way?"""

    if _secret(choice) or not option_blockers(choice, character):
        return False

    rich = cast(Character, {**character, "money": 100_000})
    return not option_blockers(choice, rich)


def _save_entry(choice: Option, character: Character) -> Option:
    entry = choice.copy()
    price = price_of(choice, character)
    entry["save_for"] = price
    entry["label"] = f"Save for: {choice['label']}"
    entry["description"] = f"{price} money needed. Makes it the savings goal."
    entry["choice_key"] = f"save:{choice['choice_key']}"
    return entry


def menu_locked(kind: str, character: Character) -> list[tuple[Option, list[str]]]:
    """What the shop or the homes show but can't offer yet, with the reasons."""

    return [
        (entry, _plain_reasons(entry, character))
        for entry in menu_entries(kind, character)
        if option_blockers(entry, character)
        and not _owned(entry, character)
        and not _secret(entry)
        and not (kind in MENUS_TO_SAVE_FOR and _saveable(entry, character))
    ]


def _plain_reasons(choice: Option, character: Character) -> list[str]:
    """Why it can't be had yet, in words a player would use."""

    needed = choice.get("conditions", {})
    reasons = []

    if "living" in needed:
        wanted = needed["living"]
        wanted = [wanted] if isinstance(wanted, str) else wanted

        if character["living"] not in wanted:
            names = " or ".join(HOUSING[home][0].lower() for home in wanted)
            reasons.append(f"needs: {names}")

    if "driving" in needed.get("experiences", []) and "driving" not in database.get_experiences():
        reasons.append("needs a driving licence")

    if JOB_FLAG in needed.get("flags", []) and JOB_FLAG not in character["flags"]:
        reasons.append("needs a job")

    price = price_of(choice, character)

    if character["money"] < price:
        reasons.append(f"{price - max(0, character['money'])} money short")

    return reasons or option_blockers(choice, character)


def start_saving(choice: Option) -> str:
    """Make a "save for" choice the savings goal; returns what to announce."""

    key = choice["choice_key"].removeprefix("save:")
    label = choice["label"].removeprefix("Save for: ")
    database.set_savings_goal(key, label, choice["save_for"])
    return f"Now saving up for **{label}** ({choice['save_for']} money)."


def menu_options(kind: str, character: Character, keys: list[str] | None = None) -> list[Option]:
    """
    The menu vote's options: the choices, then "Buy nothing" or "Do nothing".

    keys are the choice_keys saved when a vote opened: the vote then
    keeps exactly those choices, in that order, so the vote letters
    don't move if the character changes while it's open.
    """

    if keys is None:
        choices = menu_choices(kind, character)

        if kind in MENUS_TO_SAVE_FOR:
            choices += [
                _save_entry(entry, character)
                for entry in menu_entries(kind, character)
                if _saveable(entry, character) and not _owned(entry, character)
            ]

        # Too many for the buttons: a different lot misses out each day.
        if len(choices) > MAX_MENU_CHOICES:
            start = character["day"] % len(choices)
            choices = (choices[start:] + choices[:start])[:MAX_MENU_CHOICES]
    else:
        by_key = {entry["choice_key"]: entry for entry in menu_entries(kind, character)}
        by_key |= {
            f"save:{key}": _save_entry(entry, character) for key, entry in list(by_key.items())
        }
        choices = [by_key[key] for key in keys if key in by_key]

    return [*choices, MENUS[kind]["leave"]]


def menu_winner(votes: VoteCounts) -> int | None:
    """
    The option more than VOTE_SHARE_TO_PICK_MENU_CHOICE of the votes picked, or None when
    nothing has a majority (or nobody voted).
    """

    total = sum(votes.values())

    for index, count in votes.items():
        if total and count > total * VOTE_SHARE_TO_PICK_MENU_CHOICE:
            return index

    return None


def take_choice(
    kind: str,
    choice: Option,
    votes: VoteCounts | None = None,
    winner: int | None = None,
    roll: int | None = None,
) -> MenuReport:
    """
    Do what the community picked from a menu and save it: costs, the
    roll's effects, flags, faction standing and follow-ups. The day doesn't move on.

    votes is {option index: count} from the vote and winner the picked
    index (leave both out for an offline pick). report["blocked"] lists
    why it couldn't happen any more (too dear, already owned...);
    nothing changes then.
    """

    character_before = database.get_character()

    report: MenuReport = {
        "kind": kind,
        "choice": choice,
        "character_before": character_before,
        "character_after": character_before,  # the character after the choice, filled in below
        "blocked": option_blockers(choice, character_before),
        "result": None,
        "flag_changes": [],
        "combos": [],
        "rep_changes": [],
        "mark_news": [],
        "money_news": [],
        "experience_changes": [],
        "scheduled": [],
        "votes": votes,
        "voter_count": sum(votes.values()) if votes else None,
    }

    if report["blocked"]:
        report["character_after"] = character_before
        return report

    extra = vote_modifiers(votes, winner, character_before["vote_streak"]) if votes else []
    # A witch's Friday the 13th is on every roll, menus included.
    extra += omen_modifiers(flag_omen(character_before))
    result = resolve_option(choice, character_before, roll=roll, extra_modifiers=extra)

    database.update_character(result["effects"])
    report["mark_news"] = note_marks(character_before, database.get_character())

    if result["sets"]:
        database.set_character(**result["sets"])

    if result["flag_changes"]:
        database.set_character(
            flags=apply_flag_changes(database.get_character()["flags"], result["flag_changes"])
        )

    apply_cast_changes(result["cast_changes"])

    if result["friend_name"]:
        name_best_friend(result["friend_name"])

    if result["partner_name"]:
        name_partner(result["partner_name"])

    report["experience_changes"] = apply_experience_changes(
        result["experience_changes"], character_before["day"]
    )

    # Standing with the factions: the choice's own "rep", and its card's
    # faction by the outcome, as for the day's event (factions.py).
    card = get_event(choice["event_id"])

    if card:
        report["rep_changes"] = apply_rep_changes(rep_changes(card, result))

    sync_henchperson(database.get_character())  # a henchperson just hired gets a name
    report["money_news"] = sync_investments()  # money put into a pot, or taken out
    report["combos"] = sync_moodlets(result["flag_changes"], starts=character_before["day"])

    if result["followup"]:
        day = character_before["day"] + result["followup"]["in_days"]
        database.schedule_event(result["followup"]["event"], day)
        report["scheduled"].append((result["followup"]["event"], day))

    report["scheduled"] += book_chain_events(
        choice["event_id"], choice, result["outcome"], character_before["day"]
    )

    database.save_history(
        character_before["day"],
        choice["event_id"],
        MENUS[kind]["title"],
        choice["label"],
        (votes or {}).get(winner, 1) if winner is not None else 1,
        result["roll"],
        result["outcome"],
        voters=report["voter_count"],
        age=character_before["age"],
        option_key=choice.get("key"),
    )

    goal = database.get_savings_goal()

    if goal and goal[0] == choice.get("choice_key"):
        database.clear_savings_goal()
        database.update_character({"happiness": SAVINGS_GOAL_JOY})
        report["goal_reached"] = True

    now = database.get_character()

    if now["place"] != character_before["place"]:
        report["place_news"] = moved(character_before, now)

    report["result"] = result
    report["flag_changes"] = result["flag_changes"]
    report["character_after"] = database.get_character()
    record_menu_causes(report)

    return report
