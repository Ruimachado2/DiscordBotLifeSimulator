"""
The possessed voter: now and then, as a poll closes, one voter's vote is
secretly turned round to the opposite option. Nobody knows until the
results, which name the voter and say whether it changed the outcome.
"""

import random

from .data.constants import POSSESSION_CHANCE, VOTERS_TO_ALLOW_POSSESSION
from .types import Option, Possession, UserVotes, VoteCounts


def possess(
    user_votes: UserVotes,
    options: list[Option],
    weights: dict[int, float] | None = None,
) -> Possession | None:
    """
    Maybe possess one voter: {user_id: option_index} is the poll's
    votes. Their vote moves to the option opposite it in the list (A
    becomes the last option, B the one before...), or a random other
    option when theirs is in the middle. A veto vote becomes a vote for
    any real option. weights makes some voters likelier to be picked
    (tokens.py: players the character dislikes); a weight of 0 means
    never. Returns who and what, or None.
    """

    if len(user_votes) < VOTERS_TO_ALLOW_POSSESSION or random.random() >= POSSESSION_CHANCE:
        return None

    if len(possessable_options(options)) < 2:
        return None

    voters = sorted(user_votes)

    if weights is None:
        voter = random.choice(voters)
    else:
        chances = [weights.get(user, 1.0) for user in voters]

        if not any(chances):
            return None

        voter = random.choices(voters, weights=chances)[0]

    was = user_votes[voter]
    return {"voter": voter, "was": was, "now": turned_vote(was, options)}


def possessable_options(options: list[Option]) -> list[int]:
    """The options a possessed vote can move to (not the veto)."""

    return [index for index, option in enumerate(options) if not option.get("veto")]


def turned_vote(was: int, options: list[Option]) -> int:
    """
    Where a possessed vote goes: the option opposite it in the list (A
    becomes the last option, B the one before...), or a random other
    option when it's in the middle. A veto vote goes to any real option.
    Needs at least two real options.
    """

    real = possessable_options(options)

    if was not in real:
        return random.choice(real)

    now = real[len(real) - 1 - real.index(was)]

    if now == was:
        now = random.choice([index for index in real if index != was])

    return now


def honest_votes(votes: VoteCounts, possession: Possession) -> VoteCounts:
    """The vote counts as they would have been without the possession."""

    honest = dict(votes)
    honest[possession["now"]] -= 1
    honest[possession["was"]] = honest.get(possession["was"], 0) + 1

    return {index: count for index, count in honest.items() if count}


def possession_changed_result(votes: VoteCounts, possession: Possession, winner: int) -> bool:
    """Would the honest votes have picked something else for sure?"""

    honest = honest_votes(votes, possession)
    highest = max(honest.values())

    return honest.get(winner, 0) < highest
