"""
Investing (engine/investments.py has the rules): places to put money that
grow or shrink every night until it's taken out again.

A card puts money in with its cost and the flag "invest_<id>" (the cost
must be the pot's stake), and takes it out with "cash_out_<id>"
(events/activities/invest.py, picked with /activity).
"""

from ..types import Pot

POTS: dict[str, Pot] = {
    "savings": {
        "name": "Savings account",
        "emoji": "🏦",
        "stake": 40,
        "low": 0.005,
        "high": 0.005,
        "crash_chance": 0.0,
    },
    "bakery": {
        "name": "Shares in the bakery",
        "emoji": "🥖",
        "stake": 40,
        "low": -0.05,
        "high": 0.07,
        "crash_chance": 0.01,
    },
    "hamster": {
        "name": "The hamster fund",
        "emoji": "🐹",
        "stake": 40,
        "low": -0.16,
        "high": 0.21,
        "crash_chance": 0.035,
    },
}

# What a crash takes off a pot's value.
CRASH_LOSS = 0.5

# No pot grows past this many times its stake, so money can't run away.
MOST_TIMES_STAKE = 5

# Taking a risky pot out at this many times the stake or more earns
# Sold at the Top.
TIMES_STAKE_TO_SELL_HIGH = 2
