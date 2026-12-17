"""
Moments for the whole channel: the weekly high-stakes poll, players
predicting how the roll will go (/predict), and who voted for a death.
The Discord side (game/cycle.py) decides which poll is high stakes and
collects the guesses; the rules are here.
"""

from datetime import date

import database

from .data.constants import (
    HIGH_STAKES_WEEKDAY,
    MIXED_SUCCESS,
    PREDICTION_INTERACTIONS,
    PREDICTION_JACKPOT_TOKENS,
    PREDICTIONS,
)
from .data.tokens import PERSONAL_TOKENS_MAX
from .tokens import count_interactions, player
from .types import Changes, RollResult, UserVotes


def is_high_stakes_date(day: date) -> bool:
    """Is this the day of the week with a high-stakes poll?"""

    return day.weekday() == HIGH_STAKES_WEEKDAY


def _times(changes: Changes, stakes: float) -> Changes:
    return {stat: round(value * stakes) for stat, value in changes.items()}


def raise_stakes(result: RollResult, stakes: float) -> RollResult:
    """The roll's result with every stat change, good and bad, multiplied."""

    if stakes == 1:
        return result

    return {
        **result,
        "costs": _times(result["costs"], stakes),
        "roll_changes": _times(result["roll_changes"], stakes),
        "effects": _times(result["effects"], stakes),
    }


def prediction_came_true(guess: str, result: RollResult) -> bool:
    """Did this guess (a key of PREDICTIONS) match the roll?"""

    if guess == "natural_20":
        return result["roll"] == 20
    if guess == "natural_1":
        return result["roll"] == 1
    if guess == "success":
        return result["level"] >= MIXED_SUCCESS
    if guess == "failure":
        return result["level"] < MIXED_SUCCESS

    return False


def settle_predictions(guesses: dict[int, str], result: RollResult) -> list[tuple[int, str, bool]]:
    """
    Reward the players who guessed right: interactions for a success or
    failure, a personal token for a natural 20 or 1. Returns (user_id,
    guess, earned a token) for each right guess.
    """

    right = []

    for user_id, guess in guesses.items():
        if guess not in PREDICTIONS or not prediction_came_true(guess, result):
            continue

        earned = False

        if guess in ("natural_20", "natural_1"):
            tokens = player(user_id)["tokens"]
            new = min(PERSONAL_TOKENS_MAX, tokens + PREDICTION_JACKPOT_TOKENS)
            database.set_player(user_id, tokens=new)
            earned = new > tokens
        else:
            for _ in range(PREDICTION_INTERACTIONS):
                earned = bool(count_interactions([user_id])) or earned

        right.append((user_id, guess, earned))

    return right


def blamed_voters(user_votes: UserVotes, winner: int | None) -> list[int]:
    """The players who voted for the option that was played."""

    return sorted(user for user, option in user_votes.items() if option == winner)
