"""
Playing one day: play_day() puts all the other pieces together.
"""

import random
from typing import Literal

import database

from .daily import daily_upkeep, kill, old_age_death_chance
from .data.constants import (
    FATE_BONUS,
    FOLLOWUP_GRACE_DAYS,
    MIXED_SUCCESS,
    STREAK_MIN_VOTERS,
    TOKEN_EVERY,
    TOKENS_MAX,
)
from .dates import omen_for, omen_modifiers
from .effects import apply_flag_changes, resolve_sets
from .growth import (
    Leanings,
    choice_leanings,
    grow_personality,
    next_momentum,
    personality_changes,
    stat_leanings,
)
from .helpers import merge
from .lives import check_achievements, epitaph_options, record_life
from .names import personalise, sync_names
from .options import available_options, real_options
from .partner import partner_text, sync_partner
from .rolls import resolve_option, vote_modifiers
from .stages import days_per_year, form_of
from .types import DayReport, Event, Omen


def play_day(
    event: Event,
    option_index: int | None = None,
    votes: dict[int, int] | None = None,
    roll: int | None = None,
    omen: Omen | Literal["auto"] | None = "auto",
    lucky: bool = False,
) -> DayReport:
    """
    Play out one whole day and save everything: the chosen option's
    roll and effects, daily upkeep, death checks and the new day.

    option_index is the winning option (None when nobody voted).
    votes is {option_index: count} from the poll; leave it out when there
    was no real poll (offline picks), and the voting rules (agreement,
    split, turnout streak) don't apply.
    omen is today's omen ("auto" works it out; None for no omen).
    lucky: the community armed a token to reroll a failed roll.

    If the community vetoed the event, nothing else happens: a token is
    spent and report["vetoed"] is True, and the day doesn't move on.
    Returns a report of everything that happened, for display.
    """

    before = database.get_character()
    event = personalise(event, before)

    if omen == "auto":
        omen = omen_for(before)

    report: DayReport = {
        "event": event,
        "before": before,
        # The character after the event and at the end of the day, filled in below.
        "after_event": before,
        "after": before,
        "option": None,
        "result": None,
        "upkeep": [],
        "died": False,
        "cause": None,
        "birthday": False,
        "flag_changes": [],
        "scheduled": [],
        "chosen": None,
        "fate": False,
        "voters": None,
        "streak": before["vote_streak"],
        "achievements": [],
        "life": None,
        "form_change": None,
        "no_vote": bool(event.get("no_vote")),
        "omen": omen,
        "vetoed": False,
        "token_earned": False,
        "lucky": None,
        "epitaphs": None,
        "momentum": None,
        "personality_changes": [],
        "new_partner": None,
    }
    leanings: Leanings = {}

    # A veto throws the event away: nothing else happens today.
    if option_index is not None and available_options(event, before)[option_index].get("veto"):
        database.set_character(tokens=before["tokens"] - 1)
        report["vetoed"] = True
        report["after_event"] = report["after"] = database.get_character()
        return report

    # The turnout streak counts days with enough voters, and every
    # TOKEN_EVERY days of it earn the community a token.
    extra = omen_modifiers(omen)

    if votes is not None:
        voters = sum(votes.values())
        streak = before["vote_streak"] + 1 if voters >= STREAK_MIN_VOTERS else 0
        database.set_character(vote_streak=streak)
        report["voters"] = voters
        report["streak"] = streak

        if streak and streak % TOKEN_EVERY == 0 and before["tokens"] < TOKENS_MAX:
            database.set_character(tokens=before["tokens"] + 1)
            report["token_earned"] = True

        if option_index is not None:
            extra += vote_modifiers(votes, option_index, streak)

    # 1. The community's decision.
    if option_index is not None:
        chosen = available_options(event, before)[option_index]
        option = chosen

        if chosen.get("fate"):
            option = random.choice(real_options(event, before))
            extra.append(("Fate's blessing", FATE_BONUS))
            report["fate"] = True

        report["chosen"] = chosen
        result = resolve_option(option, before, roll=roll, extra_modifiers=extra)

        # A lucky token rerolls a failure (the better roll counts). Only
        # tokens the community had when the poll opened can be used.
        tokens = database.get_character()["tokens"]

        if (
            lucky
            and before["tokens"]
            and not event.get("no_tokens")
            and result["level"] < MIXED_SUCCESS
        ):
            second = resolve_option(option, before, extra_modifiers=extra)
            database.set_character(tokens=tokens - 1)
            report["lucky"] = (result["roll"], second["roll"])

            if second["level"] > result["level"]:
                result = second

        # Momentum: successes (or failures) in a row.
        momentum = next_momentum(before["momentum"], result["level"])
        database.set_character(momentum=momentum)
        report["momentum"] = (before["momentum"], momentum)

        # What the community's pick says about who the character is
        # (not for random picks: fate or no-vote nights).
        if not report["fate"] and not report["no_vote"]:
            leanings = choice_leanings(chosen, real_options(event, before), before)

        database.update_character(result["effects"])

        if result["sets"]:
            database.set_character(**result["sets"])

        # The event's own "sets" (flags, ...) happen whatever was chosen.
        event_sets = resolve_sets(event.get("sets"), before)
        flag_changes = event_sets.pop("flags", []) + result["flag_changes"]

        if event_sets:
            database.set_character(**event_sets)

        if flag_changes:
            database.set_character(
                flags=apply_flag_changes(database.get_character()["flags"], flag_changes)
            )

        now = database.get_character()

        if now["form"] != before["form"]:
            report["form_change"] = (before["form"], now["form"])
            database.set_character(form_day=before["day"])

            if now["form"] != "human":
                flag_changes.append(f"was_{now['form']}")
                database.set_character(
                    flags=apply_flag_changes(now["flags"], [f"was_{now['form']}"])
                )

        report["flag_changes"] = flag_changes

        # Follow-ups: the event's own, then the option's.
        for followup in (event.get("followup"), result["followup"]):
            if followup:
                day = before["day"] + followup["in_days"]
                database.schedule_event(followup["event"], day)
                report["scheduled"].append((followup["event"], day))

        database.unschedule(event["id"], before["day"])

        database.save_history(
            before["day"],
            event["id"],
            event["title"],
            option["label"] + (" (fate)" if report["fate"] else ""),
            (votes or {}).get(option_index, 1),
            result["roll"],
            result["outcome"],
            voters=report["voters"],
            fate=report["fate"],
            age=before["age"],
        )

        report["option"] = option
        report["result"] = result

        if result["deadly"]:
            kill(result["deadly"])
        elif database.get_character()["health"] <= 0:
            kill(f'Didn\'t survive "{event["title"]}" (the community chose: {option["label"]})')

    report["after_event"] = database.get_character()

    database.drop_expired(before["day"] - FOLLOWUP_GRACE_DAYS)

    # 2. Daily upkeep: wages, rent, recovery, stats settling.
    if report["after_event"]["alive"]:
        upkeep = daily_upkeep(report["after_event"])
        report["upkeep"] = upkeep

        database.update_character(merge(*(c for _, c in upkeep)))

        character = database.get_character()

        if character["health"] <= 0:
            if form_of(character).get("worn_out"):
                kill(form_of(character)["worn_out"])
            elif character["stress"] >= 80:
                kill("Worn out by stress")
            else:
                kill("Their health finally gave out")

        elif random.random() < old_age_death_chance(character["age"], character["form"]):
            kill("Died peacefully of old age")

        # The personality slowly grows from choices and how life goes.
        character = database.get_character()

        if character["alive"]:
            personality, leaning, _ = grow_personality(
                character, leanings, stat_leanings(character)
            )
            database.set_character(personality=personality, leanings=leaning)

    # 3. A new day (only for the living).
    sync_names()
    sync_partner()
    character = database.get_character()

    if character["alive"]:
        database.advance_day(days_per_year(character["age"]))
        after = database.get_character()
        report["birthday"] = after["age"] != before["age"]
    else:
        after = character
        report["died"] = True
        report["cause"] = character["cause_of_death"]

    report["after"] = after
    report["personality_changes"] = personality_changes(before, after)

    if before["partner"] == "single" and after["partner"] != "single":
        report["new_partner"] = partner_text(after)

    database.save_daily_stats(after, before["day"])

    # 4. Achievements, and the hall of past lives when a life ends.
    report["achievements"] = check_achievements(after, report["died"])

    if report["died"]:
        life = record_life(after)
        report["life"] = life
        report["epitaphs"] = epitaph_options(after, life)

    return report
