"""
Voter credit: what each voter did during a life, and the awards shown
when it ends.
"""

from .data.constants import VOTER_AWARDS


def credit_voters(user_votes, options, winner, result):
    """
    What each voter gets credited with for a day's poll, as
    {user_id: {stat: amount}}: voting at all, backing the winner,
    voting for a deadly option or fate, and being behind a natural 20
    (lucky) or a natural 1 (jinxed).
    """

    credits = {}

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


def voter_awards(stats):
    """
    The end-of-life awards from each voter's stats in this life, as
    [(title, name, description)]. A tie goes to whoever voted on more days.
    """

    awards = []

    for stat, title, text, minimum in VOTER_AWARDS:
        best = max(stats, key=lambda row: (row[stat], row["days"]),
                   default=None)

        if best and best[stat] >= minimum:
            awards.append((title, best["name"] or "Someone",
                           text.format(n=best[stat])))

    return awards
