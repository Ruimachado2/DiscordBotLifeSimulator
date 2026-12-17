"""
Voter credit: what each voter did during a life, and the awards shown
when it ends.
"""

from .data.constants import VOTER_AWARDS
from .tokens import with_token_stats
from .types import Option, RollResult, Row, UserVotes


def credit_voters(
    user_votes: UserVotes,
    options: list[Option],
    winner: int | None,
    result: RollResult | None,
) -> dict[int, dict[str, int]]:
    """
    What each voter gets credited with for a day's poll, as
    {user_id: {stat: amount}}: voting at all, backing the winner,
    voting for a deadly option or fate, and being behind a natural 20
    (lucky) or a natural 1 (jinxed).
    """

    credits: dict[int, dict[str, int]] = {}

    for user_id, index in user_votes.items():
        if index >= len(options):
            continue

        option = options[index]
        won = index == winner
        roll = result["roll"] if (won and result) else None
        credits[user_id] = {
            "days": 1,
            "backed_winner": int(won),
            "deadly": int(bool(option.get("deadly"))),
            "fate": int(bool(option.get("fate"))),
            "lucky": int(roll == 20),
            "jinxed": int(roll == 1),
        }

    return credits


def voter_awards(stats: list[Row]) -> list[tuple[str, str, str]]:
    """
    The end-of-life awards from each voter's stats in this life, as
    [(title, name, description)]. A tie goes to whoever voted on more days.
    """

    awards: list[tuple[str, str, str]] = []
    stats = with_token_stats(stats)

    for stat, title, text, minimum in VOTER_AWARDS:
        best = max(stats, key=lambda row: (row[stat], row["days"]), default=None)

        if best and best[stat] >= minimum:
            awards.append((title, best["name"] or "Someone", text.format(n=best[stat])))

    return awards
