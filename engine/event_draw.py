"""
Choosing the day's event: what can happen, follow-ups that are due,
and the weighted draw.
"""

import random
from collections.abc import Container, Iterable, Mapping
from typing import NamedTuple

import database
from events import EVENTS, get_event

from .consequences import follows_from_past, quiet_days
from .crossovers import crossover_weights
from .data.consequences import (
    CONSEQUENCE_FACTOR,
    CONSEQUENCE_FACTOR_PER_QUIET_DAY,
    CONSEQUENCE_MAX_FACTOR,
    DAYS_TO_REPEAT_CONSEQUENCE,
    QUIET_DAYS_TO_GUARANTEE_CONSEQUENCE,
)
from .data.constants import (
    CATEGORY_RECENT_DAYS,
    CATEGORY_RECENT_FACTOR,
    RECENT_EVENTS_BLOCKED,
    REPEAT_MIN_FACTOR,
    REPEAT_WINDOW_DAYS,
    STAGE_IDS,
    WISH_EXTRA_WEIGHT,
)
from .data.factions import FACTIONS
from .dates import current_season
from .echoes import echo_days, echoed_day
from .effects import traits_of
from .factions import faction_of
from .meltdowns import meltdown_event
from .menus import menu_of
from .mutations import can_mutate
from .options import meets_conditions, real_options, unmet_conditions
from .personality import personality_weight
from .places import fits_place, is_home
from .stages import fits_age, fits_form, stage_of
from .storyteller import STORYTELLER_CARD, needs_storyteller
from .types import Character, Event, Season, Trait
from .wanted import ambush_event
from .wishes import wish_categories


def past_event_ids() -> set[str]:
    """Ids of every event that has already happened."""

    ids: set[str] = set()

    for event_id, title in database.get_past_events():
        if event_id:
            ids.add(event_id)
        else:
            # Saved before ids were recorded: match by title.
            ids.update(e["id"] for e in EVENTS if e["title"] == title)

    return ids


def recent_event_titles() -> set[str]:
    history = database.get_history()
    return {item["event_title"] for item in history[:RECENT_EVENTS_BLOCKED]}


def recent_draws(character: Character) -> dict[str, int]:
    """{event_id: days since it happened} for the last REPEAT_WINDOW_DAYS."""

    day = character["day"]
    return {
        event_id: day - last
        for event_id, last in database.get_recent_days(day - REPEAT_WINDOW_DAYS).items()
    }


def repeat_factor(event: Event, state: "DrawState") -> float:
    """
    How much less likely a recent event is: REPEAT_MIN_FACTOR the day after,
    back to normal at the end of REPEAT_WINDOW_DAYS. Recent categories too.
    """

    factor = 1.0
    days = state.recent.get(event["id"])

    if days is not None:
        factor *= REPEAT_MIN_FACTOR + (1 - REPEAT_MIN_FACTOR) * min(1, days / REPEAT_WINDOW_DAYS)

    if event.get("category") in state.recent_categories:
        factor *= CATEGORY_RECENT_FACTOR

    return factor


def event_blockers(event: Event, character: Character, happened: set[str]) -> list[str]:
    """
    Readable reasons why an event can't happen right now (ignoring the
    recent-repeat rule); empty if it can.
    """

    reasons: list[str] = []

    if menu_of(event):
        reasons.append(f"part of the {menu_of(event)} menu: players pick it themselves")

    if event.get("meltdown"):
        reasons.append("only happens as a stress meltdown")

    if event.get("ambush"):
        reasons.append(f"only happens as an ambush while wanted by {event['ambush']}")

    if not fits_age(event, character["age"]):
        allowed = "/".join(event.get("stages") or STAGE_IDS)
        reasons.append(
            f"age {character['age']} ({stage_of(character['age']).id}) "
            f"not in {allowed}"
            + (
                f" ages {event.get('min_age', '')}-{event.get('max_age', '')}"
                if "min_age" in event or "max_age" in event
                else ""
            )
        )

    if not fits_form(event, character):
        reasons.append(f"not for a {character['form']}")

    if event.get("category") == "mutations" and not can_mutate(character):
        reasons.append(f"a {character['form']} can't mutate")

    if not fits_place(event, character):
        reasons.append(
            f"happens in {event.get('place', 'home')}, the character is in "
            f"{character.get('place', 'home')}"
        )

    if event.get("echo") and echoed_day(event, character) is None:
        reasons.append(f"no past {event['echo']} to bring up")

    reasons += unmet_conditions(event.get("conditions"), character)

    options = len(real_options(event, character))

    if options < 2:
        reasons.append(f"only {options} option(s) available")

    if event.get("once") and event["id"] in happened:
        reasons.append("already happened (once)")

    if not fits_season(event):
        reasons.append(f"only in season '{event['season']}'")

    return reasons


def fits_season(event: Event) -> bool:
    """A seasonal card ("season": "spooky") only happens in its season."""

    if "season" not in event:
        return True

    season = current_season()
    return season is not None and season["id"] == event["season"]


# Cards that are never drawn at random are left out once, and most cards
# always have two free options, so neither needs checking on every draw.
_DRAWABLE = [
    event
    for event in EVENTS
    if not menu_of(event)
    and not event.get("followup_only")
    and not event.get("meltdown")
    and not event.get("ambush")
]
_MENU_CARDS = {event["id"] for event in EVENTS if menu_of(event)}
_ALWAYS_HAS_OPTIONS = {
    event["id"]
    for event in EVENTS
    if sum(
        not option.get("conditions") and "money" not in option["effects"]
        for option in event["options"]
    )
    >= 2
}


def has_enough_options(event: Event, character: Character) -> bool:
    """Would the poll have at least two options of the event's own?"""

    return event["id"] in _ALWAYS_HAS_OPTIONS or len(real_options(event, character)) >= 2


def can_happen(
    event: Event,
    character: Character,
    happened: set[str],
    echoes: dict[str, bool] | None = None,
) -> bool:
    """
    Same rules as event_blockers, but stops at the first one that fails.
    When many cards are checked for the same character and day, pass the
    same empty "echoes" dict to each, so the history is searched once for
    each kind of echo rather than once for every echo card.
    """

    return (
        event["id"] not in _MENU_CARDS
        and fits_age(event, character["age"])
        and fits_form(event, character)
        and fits_place(event, character)
        and _can_happen_here(event, character, happened, {} if echoes is None else echoes)
    )


def _can_happen_here(
    event: Event, character: Character, happened: set[str], echoes: dict[str, bool]
) -> bool:
    """The rest of can_happen(), for a card that fits the age, form and place."""

    return (
        fits_season(event)
        and not (event.get("once") and event["id"] in happened)
        and meets_conditions(event.get("conditions"), character)
        and (not event.get("echo") or _has_echo(event["echo"], character, echoes))
        and has_enough_options(event, character)
    )


# The drawable cards for each (age, form, place) asked about so far: those
# three only depend on the card, so most cards are ruled out once, not daily.
_DRAWABLE_BY_WHERE: dict[tuple[int, str, str], list[Event]] = {}


def _drawable_where(character: Character) -> list[Event]:
    """The cards of _DRAWABLE that fit the character's age, form and place."""

    where = (character["age"], character.get("form", "human"), character.get("place", "home"))

    if where not in _DRAWABLE_BY_WHERE:
        _DRAWABLE_BY_WHERE[where] = [
            event
            for event in _DRAWABLE
            if fits_age(event, character["age"])
            and fits_form(event, character)
            and fits_place(event, character)
        ]

    return _DRAWABLE_BY_WHERE[where]


def _has_echo(kind: str, character: Character, echoes: dict[str, bool]) -> bool:
    """Is there a past day for this kind of echo to bring up? Remembered in "echoes"."""

    if kind not in echoes:
        echoes[kind] = bool(echo_days(kind, character))

    return echoes[kind]


def due_followup(
    character: Character,
    happened: set[str],
    scheduled: Iterable[tuple[str, int]],
    echoes: dict[str, bool] | None = None,
) -> Event | None:
    """
    The first scheduled follow-up that is due and can happen, if any.
    Cards that can wait only happen when no other one is due, so an
    everyday sequel never holds up the next part of a story.
    """

    waiting_card: Event | None = None

    for event_id, day in scheduled:
        if day > character["day"]:
            break

        event = get_event(event_id)

        if not event or not can_happen(event, character, happened, echoes):
            continue

        if not event.get("can_wait"):
            return event

        waiting_card = waiting_card or event

    return waiting_card


def eligible_events(
    character: Character,
    happened: set[str],
    recent_titles: set[str],
    scheduled: Iterable[tuple[str, int]] = (),
) -> tuple[list[Event], str]:
    """
    The events that could be picked today, and which rule produced the
    list: "follow-up", "the past", "normal", "allowing repeats" or
    "fallback". A follow-up that is due always comes first; after a long
    time with nothing from the past, an event that follows from an earlier
    choice does.
    """

    echoes: dict[str, bool] = {}
    followup = due_followup(character, happened, scheduled, echoes)

    if followup:
        return [followup], "follow-up"

    possible = [
        event
        for event in _drawable_where(character)
        if _can_happen_here(event, character, happened, echoes)
    ]

    fresh = [e for e in possible if e["title"] not in recent_titles]

    if quiet_days(character) >= QUIET_DAYS_TO_GUARANTEE_CONSEQUENCE:
        causes = database.get_causes()
        lately = database.get_recent_days(character["day"] - DAYS_TO_REPEAT_CONSEQUENCE)
        consequences = [e for e in fresh if e["id"] not in lately and follows_from_past(e, causes)]

        if consequences:
            return consequences, "the past"

    if fresh:
        return fresh, "normal"

    if possible:
        return possible, "allowing repeats"

    # Nothing fits: fall back to any ordinary event that still has
    # at least two options the character can pick.
    fallback = [
        event
        for event in _DRAWABLE
        if not event.get("conditions")
        and fits_form(event, character)
        and fits_place(event, character)
        and not event.get("once")
        and has_enough_options(event, character)
    ]

    return fallback, "fallback"


def days_in_form(character: Character) -> int:
    """How many days the character has been in their current form."""

    return character["day"] - character.get("form_day", 1)


class DrawState(NamedTuple):
    """What decides today's chances, worked out once for all the events (draw_state())."""

    recent: Mapping[str, int]
    """recent_draws(): events and categories seen lately are less likely."""
    recent_categories: Container[str | None]
    category_weights: dict[str, float]
    """How much likelier each category is for this character today."""
    causes: Container[str]
    """What earlier choices brought about (consequences.py)."""
    consequence_factor: float
    """How much likelier events that follow from an earlier choice are."""


def draw_state(character: Character) -> DrawState:
    recent = recent_draws(character)
    recent_events = [
        get_event(event_id) for event_id, ago in recent.items() if ago <= CATEGORY_RECENT_DAYS
    ]
    wished = wish_categories()
    boosts = crossover_weights(character)
    traits = traits_of(character)
    season = current_season()

    return DrawState(
        recent=recent,
        recent_categories={event.get("category") for event in recent_events if event},
        category_weights={
            category: category_weight(category, character, wished, boosts, traits, season)
            for category in _CATEGORIES
        },
        causes=database.get_causes(),
        consequence_factor=min(
            CONSEQUENCE_MAX_FACTOR,
            CONSEQUENCE_FACTOR + CONSEQUENCE_FACTOR_PER_QUIET_DAY * quiet_days(character),
        ),
    )


_CATEGORIES = {event["category"] for event in EVENTS}


def category_weight(
    category: str,
    character: Character,
    wished: Container[str],
    boosts: Mapping[str, float],
    traits: list[tuple[str, Trait]],
    season: Season | None,
) -> float:
    """
    How much likelier events of this category are for this character: the
    personality, traits, crossovers (boosts), wants and fears (wished) and
    the season.
    """

    weight = personality_weight(category, character)

    for _, trait in traits:
        weight *= 1 + trait.get("categories", {}).get(category, 0)

    weight *= boosts.get(category, 1)

    if category in wished:
        weight *= 1 + WISH_EXTRA_WEIGHT

    if season:
        weight *= season["categories"].get(category, 1)

    return weight


def event_weight(event: Event, character: Character, state: DrawState) -> float:
    """
    How likely an event is to be drawn. "weight_grows" adds weight for
    every 10 days in the current form: vampire hunters close in. Events
    that follow from an earlier choice are likelier, unless seen lately.
    """

    weight: float = event.get("weight", 1)

    if "weight_grows" in event:
        weight += event["weight_grows"] * days_in_form(character) / 10

    if event["id"] not in state.recent and follows_from_past(event, state.causes):
        weight *= state.consequence_factor

    return weight * state.category_weights[event["category"]] * repeat_factor(event, state)


def faction_shares(character: Character) -> dict[str, float]:
    """The least share of today's draw each core faction should get."""

    shares: dict[str, float] = {}

    for key, faction in FACTIONS.items():
        if "draw_share" not in faction:
            continue

        involved = any(
            meets_conditions(rule, character) for rule in faction.get("involved_when", [])
        )
        shares[key] = faction["involved_share"] if involved else faction["draw_share"]

    return shares


def keep_factions_around(
    events: list[Event], weights: list[float], shares: Mapping[str, float]
) -> list[float]:
    """
    Raise the weights of a faction's cards, all by the same amount, until
    together they have its share of the draw. A faction already above its
    share (or with no card today) is left alone.
    """

    factions = [faction_of(event) for event in events]
    totals = dict.fromkeys(shares, 0.0)

    for faction, weight in zip(factions, weights, strict=True):
        if faction in totals:
            totals[faction] += weight

    raised: set[str] = set()

    # Raising one faction shrinks the others' share, so go round again
    # until nobody new has dropped below theirs.
    while True:
        rest = sum(w for f, w in zip(factions, weights, strict=True) if f not in raised)
        total = rest / (1 - sum(shares[f] for f in raised))
        short = {f for f, t in totals.items() if f not in raised and t and t < shares[f] * total}

        if not short:
            break

        raised |= short

    return [
        weight * shares[f] * total / totals[f] if f in raised else weight
        for f, weight in zip(factions, weights, strict=True)
    ]


def choose_event(character: Character | None = None, exclude: Container[str] = ()) -> Event:
    """Draw today's event. exclude: ids not to draw (vetoed today)."""

    if character is None:
        character = database.get_character()

    # The first day of a life: who is telling it (storyteller.py).
    if needs_storyteller(character) and STORYTELLER_CARD not in exclude:
        first = get_event(STORYTELLER_CARD)

        if first:
            return first

    # High stress can snap: a meltdown replaces the day's event (at home:
    # meltdown cards are about home life).
    meltdown = meltdown_event(character) if is_home(character) else None

    if meltdown and meltdown["id"] not in exclude:
        return meltdown

    # Someone the character wronged may catch up with them (wanted.py).
    ambush = ambush_event(character) if is_home(character) else None

    if ambush and ambush["id"] not in exclude:
        return ambush

    # Nothing is saved while the day's cards are weighed up, so each thing
    # their conditions ask about only needs reading once.
    with database.remembering():
        eligible, _ = eligible_events(
            character, past_event_ids(), recent_event_titles(), database.get_scheduled()
        )
        eligible = [e for e in eligible if e["id"] not in exclude] or eligible

        state = draw_state(character)
        weights = [event_weight(event, character, state) for event in eligible]
        weights = keep_factions_around(eligible, weights, faction_shares(character))

    return random.choices(eligible, weights=weights)[0]
