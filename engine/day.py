"""
Playing one day: play_day() puts all the other pieces together.

play_day() reads as the outline of a day; each step is a small function
below it, in the order they happen:

    _start_report()      the empty report, before anything happens
    _veto()              a vetoed event: spend a token and stop
    _count_turnout()     the vote streak and its tokens
    1. _play_choice()    the community's decision, made of:
         _pick_option()      the chosen option (or fate's pick)
         _roll()             the D20, with a lucky token's reroll
         _apply_result()     effects, sets, flags, form and place changes
         _book_followups()   follow-up events for later days
         _save_history()     the history row
         _check_event_death()
    check_wishes()       a want or a fear coming true (wishes.py)
    2. _end_of_day()     daily upkeep, health and old-age deaths,
                         depression, life away from home, growth
    3. _new_day()        the day moves on, with new wants and fears (or
                         the death is recorded)
    4. _unlock_achievements()  and the hall of past lives

The steps save to the database as they go, so each one reads the
character again when it needs the current state.
report["character_before"] stays the character as it was when the poll
opened.
"""

import random
from typing import Literal

import database

from .ambitions import book_ambition_card, update_ambition
from .biography import life_story
from .cast import apply_cast_changes, sync_cast
from .chains import book_chain_events
from .conditional_stats import inactive_stats
from .conduct import note_conduct
from .consequences import (
    event_cause,
    note_link,
    record_aftermath_causes,
    record_day_causes,
)
from .crossovers import book_reaction, reaction_triggers
from .daily import daily_upkeep, kill, old_age_death_chance
from .data.constants import (
    AGE_TO_CHOOSE_PATH,
    AGE_TO_DECIDE_UNIVERSITY,
    COMMUNITY_TOKENS_MAX,
    DEATH_HEALTH,
    DEATH_OLD_AGE,
    DEATH_STRESS,
    DEATH_WILTED,
    FATE_BONUS,
    FOLLOWUP_GRACE_DAYS,
    MILD_FAILURE,
    PATH_EVENT_ID,
    STAR_FLAG,
    STAR_HAPPINESS_MIN,
    STREAK_DAYS_TO_GET_TOKEN,
    UNIVERSITY_EVENT_ID,
    VOTERS_TO_KEEP_STREAK,
)
from .data.demon import DEMON_EMOJI, DEMON_NAME
from .dates import omen_for, omen_modifiers
from .demon import demon_money, demon_pranks, update_demon
from .depression import update_depression
from .disasters import spread_disasters
from .effects import apply_flag_changes, resolve_sets
from .experiences import apply_experience_changes
from .factions import apply_rep_changes, rep_changes
from .growth import (
    choice_leanings,
    grow_personality,
    next_momentum,
    personality_changes,
    stat_leanings,
)
from .helpers import merge
from .henchperson import sync_henchperson, take_the_fall
from .home import update_parents
from .impostor import update_impostor
from .investments import update_investments
from .lives import check_achievements, epitaph_options, life_name, record_life
from .marks import fade_marks, note_marks
from .memberships import update_memberships
from .mishaps import close_shave, freak_mishap
from .moments import raise_stakes
from .moodlets import expire_moodlets, sync_moodlets
from .mutations import resolve_random_mutations, split_new_mutations
from .mystery import update_mystery
from .names import cast_names_of, name_best_friend, name_partner, personalise_event, sync_names
from .options import available_options, real_options
from .partner import partner_text, sync_partner
from .phoenix_amulet import cheat_death
from .places import moved, send_home_if_stranded, time_passes, update_place, wilting
from .portraits import note_appearances
from .rolls import resolve_option, vote_modifiers
from .society import update_society
from .stages import days_per_year, form_of
from .thoughts import update_thoughts
from .tokens import settle_sponsors, sponsor_modifiers, update_spells
from .town_ties import update_town
from .treasure_map import update_treasure_map
from .twilight import old_age_factor
from .types import (
    Character,
    DayReport,
    Event,
    Leanings,
    Modifier,
    Omen,
    Option,
    RollResult,
    VoteCounts,
)
from .university import update_university
from .wager import update_wager
from .wishes import check_wishes, refresh_wishes

# The town's longer stories, brought up to date on every new day (town_stories.py).
TOWN_STORIES = (
    update_mystery,
    update_impostor,
    update_treasure_map,
    update_society,
    update_wager,
    update_town,
    update_memberships,
)


def play_day(
    event: Event,
    option_index: int | None = None,
    votes: VoteCounts | None = None,
    roll: int | None = None,
    omen: Omen | Literal["auto"] | None = "auto",
    lucky: bool = False,
    stakes: float = 1,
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
    stakes: how much the option's stat changes count (2 on the weekly
    high-stakes poll, moments.py).

    If the community vetoed the event, nothing else happens: a token is
    spent and report["vetoed"] is True, and the day doesn't move on.
    Returns a report of everything that happened, for display.
    """

    curr_character = database.get_character()
    event = personalise_event(event, curr_character)

    if omen == "auto":
        omen = omen_for(curr_character)

    report = _start_report(event, curr_character, omen)
    report["stakes"] = stakes

    # Which earlier choice led here (consequences.py).
    report["because"] = event_cause(event, curr_character)

    # Who the card features has now appeared in the life (/gallery).
    note_appearances(event, curr_character)

    if option_index is not None and available_options(event, curr_character)[option_index].get(
        "veto"
    ):
        return _veto(report)

    modifiers: list[Modifier] = []
    modifiers += omen_modifiers(omen)

    if votes is not None:
        _count_turnout(report, votes)

    # 1. The community's decision.
    if option_index is not None:
        modifiers += vote_modifiers(votes, option_index, report["streak"])
        modifiers += sponsor_modifiers(curr_character["day"], event, option_index)
        _play_choice(report, option_index, votes, roll, modifiers, lucky)

        if report["result"]:
            report["sponsors"] = settle_sponsors(
                curr_character["day"], event, option_index, report["result"]
            )

    report["character_after_event"] = database.get_character()
    database.drop_expired_followup_events(curr_character["day"] - FOLLOWUP_GRACE_DAYS)

    # Did the event make a want or a fear come true?
    if report["character_after_event"]["alive"] and report["result"]:
        report["wish_changes"] = check_wishes(report)
        report["character_after_event"] = database.get_character()

    # 2. Daily upkeep, 3. a new day, 4. achievements and the end of a life.
    if report["character_after_event"]["alive"]:
        _end_of_day(report)

    # The Phoenix Amulet may undo a death (phoenix_amulet.py).
    report["phoenix"] = cheat_death(database.get_character())
    # A frog can't be left somewhere with no cards for frogs (places.py).
    report["place_news"] += send_home_if_stranded(database.get_character())

    _new_day(report)
    record_aftermath_causes(report)

    # Players' blessings and curses wear off, or a natural 20 breaks the curses.
    if report["character_after"]["alive"]:
        report["spells_ended"], report["backfires"] = update_spells(report["result"])

        if report["spells_ended"]:
            report["character_after"] = database.get_character()

    _unlock_achievements(report)
    return report


def _start_report(event: Event, character: Character, omen: Omen | None) -> DayReport:
    """The report as it starts: nothing has happened yet."""

    return {
        "event": event,
        "character_before": character,
        # Filled in as the day goes on. They start as the character before the
        # event, so they're never empty and readers need no None checks.
        "character_after_event": character,
        "character_after": character,
        "option": None,
        "result": None,
        "upkeep": [],
        "died": False,
        "cause": None,
        "birthday": False,
        "flag_changes": [],
        "spells_ended": [],
        "backfires": [],
        "sponsors": [],
        "rep_changes": [],
        "cast_changes": [],
        "experience_changes": [],
        "wish_changes": [],
        "combos": [],
        "moods_ended": [],
        "scheduled": [],
        "chosen": None,
        "fate": False,
        "voter_count": None,
        "streak": character["vote_streak"],
        "achievements": [],
        "life": None,
        "because": None,
        "form_change": None,
        "no_vote": bool(event.get("no_vote")),
        "omen": omen,
        "vetoed": False,
        "token_earned": False,
        "lucky": None,
        "epitaphs": None,
        "momentum": None,
        "depression": None,
        "place_news": [],
        "ambition_news": [],
        "close_shave": [],
        "conduct_news": [],
        "mark_news": [],
        "demon_news": [],
        "story_news": [],
        "life_story": [],
        "phoenix": None,
        "hench": None,
        "disaster_news": [],
        "personality_changes": [],
        "new_partner": None,
        "stakes": 1,
    }


def _veto(report: DayReport) -> DayReport:
    """A veto throws the event away: a token is spent and nothing else happens today."""

    database.set_character(tokens=max(0, database.get_character()["tokens"] - 1))
    report["vetoed"] = True
    report["character_after_event"] = report["character_after"] = database.get_character()
    return report


def _count_turnout(report: DayReport, votes: VoteCounts) -> None:
    """
    The turnout streak counts days with enough voters, and every
    STREAK_DAYS_TO_GET_TOKEN days of it earn the community a token. The new streak
    and the token are saved and put in the report.
    """

    character_before = report["character_before"]
    voter_count = sum(votes.values())
    vote_streak = character_before["vote_streak"] + 1 if voter_count >= VOTERS_TO_KEEP_STREAK else 0
    database.set_character(vote_streak=vote_streak)
    report["voter_count"] = voter_count
    report["streak"] = vote_streak

    if (
        vote_streak
        and vote_streak % STREAK_DAYS_TO_GET_TOKEN == 0
        and character_before["tokens"] < COMMUNITY_TOKENS_MAX
    ):
        database.set_character(tokens=character_before["tokens"] + 1)
        report["token_earned"] = True


# 1. The community's decision


def _play_choice(
    report: DayReport,
    option_index: int,
    votes: VoteCounts | None,
    roll: int | None,
    modifiers: list[Modifier],
    lucky: bool,
) -> None:
    """
    Play the winning option: roll for it, apply what happens and save it
    to the history.
    """

    character_before = report["character_before"]
    option = _pick_option(report, option_index, modifiers)
    result = raise_stakes(_roll(report, option, roll, modifiers, lucky), report["stakes"])

    # A henchperson may take the fall for a failure (henchperson.py).
    report["hench"] = take_the_fall(option, result, character_before)

    # Momentum: successes (or failures) in a row.
    momentum = next_momentum(character_before["momentum"], result["level"])
    database.set_character(momentum=momentum)
    report["momentum"] = (character_before["momentum"], momentum)

    _apply_result(report, result)

    # What the channel's pick says about the character. Fate's picks say nothing.
    if not report["fate"] and not report["no_vote"]:
        report["conduct_news"], known = note_conduct(option, database.get_character())
        report["flag_changes"] += known

    _book_followups(report, result)
    report["scheduled"] += book_chain_events(
        report["event"]["id"], option, result["outcome"], character_before["day"]
    )
    _save_history(report, option, result, (votes or {}).get(option_index, 1))

    report["option"] = option
    report["result"] = result
    note_link(report)
    record_day_causes(report)
    _check_event_death(report, option, result)


def _pick_option(report: DayReport, option_index: int, modifiers: list[Modifier]) -> Option:
    """
    The option that is played. It's the one the community chose
    (report["chosen"]) unless they let fate decide: then fate picks a
    real option at random and adds its blessing to the modifiers.
    """

    event, character_before = report["event"], report["character_before"]
    chosen = available_options(event, character_before)[option_index]
    option = chosen

    if chosen.get("fate"):
        option = random.choice(real_options(event, character_before))
        modifiers.append(("Fate's blessing", FATE_BONUS))
        report["fate"] = True

    report["chosen"] = chosen
    return option


def _roll(
    report: DayReport,
    option: Option,
    roll: int | None,
    modifiers: list[Modifier],
    lucky: bool,
) -> RollResult:
    """
    Roll for the option. A lucky token rerolls a failure (the better roll
    counts). Only tokens the community had when the poll opened can be used.
    """

    character_before = report["character_before"]
    result = resolve_option(option, character_before, roll=roll, extra_modifiers=modifiers)
    tokens = database.get_character()["tokens"]

    if (
        lucky
        and character_before["tokens"]
        and not report["event"].get("no_tokens")
        and result["level"] <= MILD_FAILURE
    ):
        second_result = resolve_option(option, character_before, extra_modifiers=modifiers)
        database.set_character(tokens=tokens - 1)
        report["lucky"] = (result["roll"], second_result["roll"])

        if second_result["level"] > result["level"]:
            result = second_result

    return result


def _apply_result(report: DayReport, result: RollResult) -> None:
    """
    Save what the roll did to the character: stat effects, the option's
    sets, the event's own sets (they happen whatever was chosen), flags,
    life experiences, the cast's opinions, a change of form, and moods (moodlets).
    """

    event, character_before = report["event"], report["character_before"]
    effects = demon_money(result["effects"], character_before)

    if effects != result["effects"]:
        result["effects"] = effects
        report["demon_news"].append(
            f"{DEMON_EMOJI} {DEMON_NAME} loves a gamble: the money became {effects['money']:+d}."
        )

    database.update_character(effects)
    report["mark_news"] = note_marks(character_before, database.get_character())

    if result["sets"]:
        database.set_character(**result["sets"])

    event_sets = resolve_sets(event.get("sets"), character_before)
    new_mutations, other_flag_changes = split_new_mutations(event_sets.pop("flags", []))
    flag_changes = (
        other_flag_changes
        + resolve_random_mutations(new_mutations, character_before)
        + result["flag_changes"]
    )
    # Taking away a flag the character never had is no news.
    known = set(character_before["flags"]) | set(flag_changes)
    flag_changes = [c for c in flag_changes if not c.startswith("-") or c[1:] in known]
    event_rep = event_sets.pop("rep", {})
    report["cast_changes"] = apply_cast_changes(
        {**event_sets.pop("cast", {}), **result["cast_changes"]}
    )

    if result["friend_name"]:
        name_best_friend(result["friend_name"])

    if result["partner_name"]:
        name_partner(result["partner_name"])

    report["experience_changes"] = apply_experience_changes(
        result["experience_changes"] + event_sets.pop("experiences", []), character_before["day"]
    )

    if event_sets:
        database.set_character(**event_sets)

    if flag_changes:
        database.set_character(
            flags=apply_flag_changes(database.get_character()["flags"], flag_changes)
        )

    # A new form remembers the day it began, and leaves a was_<form> flag.
    now = database.get_character()

    if now["form"] != character_before["form"]:
        report["form_change"] = (character_before["form"], now["form"])
        database.set_character(form_day=character_before["day"])

        if now["form"] != "human":
            flag_changes.append(f"was_{now['form']}")
            database.set_character(flags=apply_flag_changes(now["flags"], [f"was_{now['form']}"]))

    # A new place remembers the day they got there (places.py).
    if now["place"] != character_before["place"]:
        report["place_news"] += moved(character_before, database.get_character())

    report["flag_changes"] = flag_changes
    report["rep_changes"] = apply_rep_changes(rep_changes(event, result, event_rep))

    # Moods just gained start their days, and two moods may fuse.
    report["combos"] = sync_moodlets(flag_changes, starts=character_before["day"] + 1)


def _book_followups(report: DayReport, result: RollResult) -> None:
    """
    Book follow-ups (the event's own, then the option's) for later days,
    and take today's event off the schedule.
    """

    event, character_before = report["event"], report["character_before"]

    for followup in (event.get("followup"), result["followup"]):
        if followup:
            day = character_before["day"] + followup["in_days"]
            database.schedule_event(followup["event"], day)
            report["scheduled"].append((followup["event"], day))

    database.unschedule(event["id"], character_before["day"])


def _save_history(report: DayReport, option: Option, result: RollResult, votes_for: int) -> None:
    """Save today's row in the history: the event, the pick and how it went."""

    event, character_before = report["event"], report["character_before"]
    database.save_history(
        character_before["day"],
        event["id"],
        event["title"],
        option["label"] + (" (fate)" if report["fate"] else ""),
        votes_for,
        result["roll"],
        result["outcome"],
        voters=report["voter_count"],
        fate=report["fate"],
        age=character_before["age"],
        option_key=option.get("key"),
    )


def _check_event_death(report: DayReport, option: Option, result: RollResult) -> None:
    """The event kills the character if the outcome was deadly or their health ran out."""

    if result["deadly"]:
        kill(result["deadly"])
    elif database.get_character()["health"] <= 0:
        title = report["event"]["title"]
        kill(f'Didn\'t survive "{title}" (the community chose: {option["label"]})')


# 2. Daily upkeep


def _end_of_day(report: DayReport) -> None:
    """
    The daily upkeep (wages, rent, recovery, stats settling), the deaths
    it can bring, and a little personality growth for the living.
    """

    upkeep = daily_upkeep(report["character_after_event"]) + demon_pranks(
        report["character_after_event"]
    )

    # Fires, floods, snails and rumours spread overnight (disasters.py).
    disaster_upkeep, report["disaster_news"] = spread_disasters(report["character_after_event"])
    upkeep += disaster_upkeep
    report["story_news"] += update_investments()
    report["upkeep"] = upkeep
    database.update_character(merge(*(changes for _, changes in upkeep)))

    character = database.get_character()

    # Under their own star, no day ends too low.
    if STAR_FLAG in character["flags"] and character["happiness"] < STAR_HAPPINESS_MIN:
        database.update_character({"happiness": STAR_HAPPINESS_MIN - character["happiness"]})
        character = database.get_character()

    if character["health"] <= 0:
        if form_of(character).get("worn_out"):
            kill(form_of(character)["worn_out"])
        elif character["stress"] >= 80:
            kill(DEATH_STRESS)
        elif wilting(character):
            kill(DEATH_WILTED)
        else:
            kill(DEATH_HEALTH)

    elif time_passes(character) and (cause := freak_mishap(character)):
        kill(cause)

    elif time_passes(character) and random.random() < old_age_death_chance(
        character["age"], character["form"]
    ) * old_age_factor(character):
        kill(DEATH_OLD_AGE)

    # Something daft nearly ends the life: a warning (mishaps.py).
    elif time_passes(character) and (near_miss := close_shave(character)):
        report["close_shave"] = [near_miss]

    # Away from home: the job at home gives up, or home waits (places.py).
    if database.get_character()["alive"]:
        report["place_news"] += update_place(database.get_character())

    # A student always has a graduation coming (university.py).
    if database.get_character()["alive"] and (
        booked := update_university(database.get_character())
    ):
        report["scheduled"].append(booked)

    # Low days build up into depression; good days lift it.
    if database.get_character()["alive"]:
        report["depression"] = update_depression(report["character_before"])

    # What the channel keeps choosing, past an ordinary day's worth (marks.py).
    if database.get_character()["alive"]:
        report["mark_news"] += fade_marks(database.get_character())

    # The personality slowly grows from choices and how life goes.
    character = database.get_character()

    if character["alive"]:
        personality, leaning, _ = grow_personality(
            character, _leanings_from_vote(report), stat_leanings(character)
        )
        database.set_character(personality=personality, leanings=leaning)


def _leanings_from_vote(report: DayReport) -> Leanings:
    """
    What the community's pick says about who the character is. Nothing
    when nobody voted or the pick was random (fate or a no-vote night).
    """

    chosen, character_before = report["chosen"], report["character_before"]

    if chosen is None or report["fate"] or report["no_vote"]:
        return {}

    return choice_leanings(
        chosen, real_options(report["event"], character_before), character_before
    )


# 3. A new day


def _new_day(report: DayReport) -> None:
    """
    Move the day on for the living (noting a birthday and moods that
    wore off), or record the
    death. Then fill in what changed over the day and save its stats.
    """

    character_before = report["character_before"]
    sync_cast(cast_names_of(report["character_after_event"]))  # a partner who left becomes the ex
    sync_names()
    sync_partner()
    sync_henchperson(database.get_character())
    character = database.get_character()

    if character["alive"]:
        database.advance_day(days_per_year(character["age"]), ages=time_passes(character))
        report["wish_changes"] += refresh_wishes(report["wish_changes"])
        report["moods_ended"] = expire_moodlets()
        character_after = database.get_character()
        report["birthday"] = character_after["age"] != character_before["age"]
        _book_university(report, character_after)
        _book_path(report, character_after)
        # The life's goal: the question on some birthdays, and its steps (ambitions.py).
        if ambition_card := book_ambition_card(character_before, character_after):
            report["scheduled"].append((ambition_card, character_after["day"]))
        report["ambition_news"] = update_ambition(character_after)
        character_after = database.get_character()
        # The town's longer stories: clues, slips, the map, tuts and the wager.
        update_parents(report)

        for update_story in TOWN_STORIES:
            report["story_news"] += update_story(report, character_after)
            character_after = database.get_character()
        # Something big may stay on their mind (thoughts.py).
        report["story_news"] += update_thoughts(report, character_after)
        character_after = database.get_character()
        # Someone may react tomorrow to a big change today (crossovers.py).
        book_reaction(report, character_after)
        # A rut brings the demon; a big change sends him away (demon.py).
        report["demon_news"] += update_demon(
            report, character_after, reaction_triggers(report, character_after)
        )
        character_after = database.get_character()
    else:
        character_after = character
        report["died"] = True
        report["cause"] = character["cause_of_death"]

    report["character_after"] = character_after
    report["personality_changes"] = personality_changes(character_before, character_after)

    if character_before["partner"] == "single" and character_after["partner"] != "single":
        report["new_partner"] = partner_text(character_after)

    database.save_daily_stats(
        character_after, character_before["day"], inactive_stats(character_after)
    )


def _book_university(report: DayReport, character_after: Character) -> None:
    """On the birthday that ends school, book the University Decision for next."""

    if report["birthday"] and character_after["age"] == AGE_TO_DECIDE_UNIVERSITY:
        database.schedule_event(UNIVERSITY_EVENT_ID, character_after["day"])
        report["scheduled"].append((UNIVERSITY_EVENT_ID, character_after["day"]))


def _book_path(report: DayReport, character_after: Character) -> None:
    """On the birthday of the four doors, book the choice for next."""

    if report["birthday"] and character_after["age"] == AGE_TO_CHOOSE_PATH:
        database.schedule_event(PATH_EVENT_ID, character_after["day"])
        report["scheduled"].append((PATH_EVENT_ID, character_after["day"]))


# 4. Achievements and the end of a life


def _unlock_achievements(report: DayReport) -> None:
    """Unlock achievements, and when the life ended, add it to the hall of past lives."""

    character_after = report["character_after"]
    report["achievements"] = check_achievements(character_after, report["died"])

    if report["died"]:
        life = record_life(character_after)
        report["life"] = life
        report["epitaphs"] = epitaph_options(character_after, life)
        report["life_story"] = life_story(
            character_after, life_name(character_after), report["cause"]
        )
