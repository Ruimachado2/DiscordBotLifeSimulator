"""
The song contest's juries (data/song_contest.py): in the final, every
faction gives points by how it really feels about the character. The
card shows them ({jury_scores}, {jury_total}, {jury_most}), and a good or
bad total sways the roll, which is the public vote.
"""

from .data.factions import FACTIONS
from .data.song_contest import (
    JURIES,
    JURY_BONUS_MAX,
    JURY_CARD,
    JURY_POINTS,
    JURY_POINTS_FROM_ENEMIES,
    JURY_POINTS_MAX,
    POINTS_TO_GET_ROLL_POINT,
)
from .factions import reputation
from .types import Event, Modifier, Option


def points_for(standing: int) -> int:
    """The points a jury gives somebody it has this standing with."""

    return next(
        (points for limit, points in JURY_POINTS if standing >= limit), JURY_POINTS_FROM_ENEMIES
    )


def jury_scores() -> dict[str, int]:
    """Every jury's points for the character right now: {faction: points}."""

    standings = reputation()
    return {faction: points_for(standings[faction]) for faction in JURIES}


def jury_bonus() -> int:
    """What the juries' total is worth on the public vote."""

    ahead = sum(jury_scores().values()) - points_for(0) * len(JURIES)
    bonus = int(ahead / POINTS_TO_GET_ROLL_POINT)

    return max(-JURY_BONUS_MAX, min(JURY_BONUS_MAX, bonus))


def jury_modifiers(option: Option) -> list[Modifier]:
    """The juries' bonus or penalty, on the final's options only."""

    if option.get("event_id") != JURY_CARD:
        return []

    bonus = jury_bonus()
    return [("The juries' points", bonus)] if bonus else []


def jury_values(event: Event) -> dict[str, str]:
    """What {jury_scores} and the like become on the final's card."""

    if event["id"] != JURY_CARD:
        return {}

    scores = jury_scores()
    lines = [
        f"{FACTIONS[faction]['emoji']} {FACTIONS[faction]['name']}: **{points}**"
        for faction, points in sorted(scores.items(), key=lambda score: score[1])
    ]
    return {
        "jury_scores": "\n".join(lines),
        "jury_total": str(sum(scores.values())),
        "jury_most": str(JURY_POINTS_MAX * len(JURIES)),
    }
