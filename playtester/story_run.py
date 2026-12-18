"""
Play one story from its first card to its end (--story), choosing each
option yourself, so a writer can read every branch as players will.

    python playtest.py --story the_lost_dog
    python playtest.py --story the_lost_dog --path "1:win, 2:loss, 1"
    python playtest.py --story the_lost_dog --set partner=dating --set flags=has_dog

--story is a story's name (its first card starts it) or one card's id.
--path says what to pick at each card, in order: the option's number,
and after a colon how the dice go: win, loss, or a number from 1 to 20
("2:win" is "pick option 2 and win"; "3:20" is a natural 20). Left out,
the option is 1 and the dice are random. --set changes the character
first, like the prompt's "set" (partner=dating, flags=a,b, money=500).

Only the story's own cards are played, one after another as each one
books the next: the days in between are skipped. If a card can't happen
to the character (its conditions aren't met) it says why and stops.
"""

import database
import engine
from engine.types import Event

from . import actions
from .output import bold, dim, heading, red, yellow
from .view_event import show_event

# What "win" and "loss" roll: a high and a low number, so the outcome
# is a success or a failure whatever the character's modifiers.
ROLL_WORDS = {"win": 17, "loss": 3}

MAX_CARDS = 40


def parse_path(path: str) -> list[tuple[int, int | None]]:
    """ "1:win, 2, 3:14" as [(option number, roll or None)]."""

    steps: list[tuple[int, int | None]] = []

    for part in filter(None, (piece.strip() for piece in path.split(","))):
        number, _, dice = part.partition(":")
        roll: int | None = None

        if dice.strip():
            word = dice.strip().lower()
            roll = ROLL_WORDS[word] if word in ROLL_WORDS else int(word)

            if not 1 <= roll <= 20:
                raise ValueError(f"the dice go from 1 to 20, not {roll}")

        steps.append((int(number), roll))

    return steps


def find_cards(story: str) -> tuple[list[Event], Event]:
    """The story's cards and the one that starts it (or just the card with this id)."""

    single = engine.get_event(story)

    if single:
        return [single], single

    cards = [card for card in engine.EVENTS if card["category"] == story]

    if not cards:
        raise ValueError(f"no story or card called '{story}'")

    starts = [card for card in cards if not card.get("followup_only")]

    if not starts:
        raise ValueError(f"every card of '{story}' waits to be booked: none can start it")

    return cards, starts[0]


def play_story(story: str, path: str, sets: list[str]) -> None:
    """Play the story card by card, following the path."""

    cards, event = find_cards(story)
    steps = parse_path(path)
    ids = {card["id"] for card in cards}

    engine.new_life(inherit=False)

    for setting in sets:
        field, _, value = setting.partition("=")
        actions.set_field(field, value)

    played = 0

    while played < MAX_CARDS:
        character = database.get_character()
        blockers = engine.event_blockers(event, character, engine.past_event_ids())

        if blockers:
            print(
                yellow(f"\n  {event['id']} can't happen to this character: {'; '.join(blockers)}")
            )

            if played:
                print(dim("  The story stops here."))
                return

            print(dim("  It is the first card, so it is played anyway."))

        options = show_event(event, character)
        number, roll = steps[played] if played < len(steps) else (1, None)

        if not 1 <= number <= len(options):
            print(red(f"  Option {number} doesn't exist: this card has {len(options)}."))
            return

        print(
            bold(f"\n  You pick {number}: {options[number - 1]['label']}")
            + dim(f"  (dice: {roll if roll else 'random'})")
        )
        report = actions.play(event, options, number - 1, roll=roll)
        database.unschedule(event["id"], 10**9)
        played += 1

        if report["died"]:
            print(red("\n  The character died: the story ends."))
            return

        booked = [(card_id, day) for card_id, day in report["scheduled"] if card_id in ids]

        if not booked:
            print(dim("\n  Nothing in this story follows. The story ends."))
            return

        booked.sort(key=lambda item: item[1])
        nxt = engine.get_event(booked[0][0])
        assert nxt is not None

        if len(booked) > 1:
            print(yellow(f"  {len(booked)} cards were booked; playing {nxt['id']} first."))

        heading(f"Next, {booked[0][1] - report['character_before']['day']} day(s) later")
        event = nxt

    print(yellow(f"\n  Stopped after {MAX_CARDS} cards."))
