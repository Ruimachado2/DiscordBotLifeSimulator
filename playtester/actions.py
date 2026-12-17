"""
Playing a day from the tester, typing votes, and changing the
character by hand (set).
"""

import database
import engine
from engine.types import DayReport, Event, Option, Possession, UserVotes, VoteCounts

from . import session
from .output import yellow
from .view_event import show_report
from .view_play import show_results


def log_note(text: str) -> None:
    if session.SESSION_LOG:
        session.SESSION_LOG.note(text)


def play(
    event: Event,
    options: list[Option],
    option_index: int | None,
    roll: int | None = None,
    votes: VoteCounts | None = None,
) -> DayReport:
    """Play the day with the option picked (or typed votes), and print the results."""

    # Some events have a "no_vote" flag, which means the player's choice is overridden by a random pick.
    # option_index = None -> would mean a skipped event.
    if event.get("no_vote") and option_index is not None:
        option_index = engine.no_vote_choice(event, database.get_character())
        votes = None
        print(yellow(f"  No vote tonight: the moon picks {chr(65 + option_index)}."))
        log_note("No-vote event: the option was picked at random")

    stakes = engine.HIGH_STAKES_MULTIPLIER if session.STAKES else 1
    report = engine.play_day(
        event, option_index, votes=votes, roll=roll, lucky=session.LUCKY, stakes=stakes
    )
    session.LUCKY = False
    session.STAKES = False

    if report["vetoed"]:
        session.VETOED.append(event["id"])
    else:
        session.VETOED.clear()

    if session.SESSION_LOG:
        if roll is not None:
            session.SESSION_LOG.note(f"Dice forced to {roll}")
        session.SESSION_LOG.day(report, votes)

    votes_text = None
    if votes:
        votes_text = "  ".join(f"{chr(65 + i)}={votes.get(i, 0)}" for i in range(len(options)))

    if session.PLAY:
        show_results(report, votes_text)
    else:
        show_report(report, votes_text)

    return report


def parse_votes(args: list[str], options: list[Option]) -> VoteCounts:
    if len(args) != len(options):
        raise ValueError(f"give one number per option ({len(options)})")
    counts = [int(a) for a in args]
    if any(c < 0 for c in counts) or not any(counts):
        raise ValueError("vote counts must be >= 0 with at least one vote")
    return {i: c for i, c in enumerate(counts) if c > 0}


def possess_counts(votes: VoteCounts, options: list[Option]) -> Possession | None:
    """
    The possessed voter, for vote counts typed in the playtester: each
    vote counts as a voter (#1, #2...). Changes votes in place and
    returns the possession, or None.
    """

    user_votes: UserVotes = {}

    for index, count in sorted(votes.items()):
        for _ in range(count):
            user_votes[len(user_votes) + 1] = index

    possession = engine.possess(user_votes, options)

    if possession:
        votes[possession["was"]] -= 1
        votes[possession["now"]] = votes.get(possession["now"], 0) + 1

        if not votes[possession["was"]]:
            del votes[possession["was"]]

    return possession


def set_field(field: str, value: str) -> None:
    if field == "flags":
        flags = [] if value == "-" else value.split(",")
        database.set_character(flags=flags)
        return

    if field == "name":
        database.set_character(life_name=value)
        return

    if field == "experiences":
        # "driving" to gain one, "-driving" to lose it (several with commas).
        changes = value.split(",")
        for change in changes:
            if change.lstrip("-") not in engine.EXPERIENCES:
                raise ValueError("experiences are " + ", ".join(engine.EXPERIENCES))
        engine.apply_experience_changes(changes, database.get_character()["day"])
        return

    if field == "personality":
        # "daring 2", "random" for a fresh roll, "-" for balanced.
        if value == "random":
            database.set_character(personality=engine.roll_personality())
        elif value == "-":
            database.set_character(personality="{}")
        else:
            scale, _, score = value.partition(" ")
            if scale not in engine.PERSONALITY:
                raise ValueError("personality must be one of " + ", ".join(engine.PERSONALITY))
            database.set_character(
                personality=engine.change_personality(database.get_character(), {scale: int(score)})
            )
        return

    if field == "form":
        if value not in engine.FORMS:
            raise ValueError(f"form must be one of {', '.join(engine.FORMS)}")
        database.set_character(form=value, form_day=database.get_character()["day"])
        return

    if field == "partner":
        if value not in engine.PARTNER_STATUSES:
            raise ValueError(f"partner must be one of {', '.join(engine.PARTNER_STATUSES)}")
        database.set_character(partner=value)
        return

    if field == "place":
        if value not in engine.PLACES:
            raise ValueError(f"place must be one of {', '.join(engine.PLACES)}")
        database.set_character(place=value, place_day=database.get_character()["day"])
        return

    if field == "living":
        if value not in engine.HOUSING:
            raise ValueError(f"living must be one of {', '.join(engine.HOUSING)}")
        database.set_character(living=value)
        return

    if field not in (
        *engine.STATS,
        "age",
        "day",
        "income",
        "children",
        "pets",
        "lovers",
        "gloom",
        "tokens",
    ):
        raise ValueError(f"unknown field '{field}'")

    number = int(value)
    if field in engine.BOUNDED_STATS:
        number = max(0, min(100, number))
    if field == "tokens":
        number = max(0, min(engine.COMMUNITY_TOKENS_MAX, number))
    database.set_character(**{field: number})
    if field == "age":
        database.set_character(year_day=0)
