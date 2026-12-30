"""
Investing (data/investments.py): money put in a pot that changes value
every night until a card takes it out. An "invest_<id>" flag means the
money is in; what it's worth is saved in the investments table. day.py
calls update_investments() every night, and menus.py sync_investments()
when a choice puts money in or takes it out.
"""

import random

import database

from .data.investments import CRASH_LOSS, MOST_TIMES_STAKE, POTS, TIMES_STAKE_TO_SELL_HIGH
from .effects import apply_flag_changes

INVEST_PREFIX = "invest_"
CASH_OUT_PREFIX = "cash_out_"
SOLD_HIGH = "sold_at_the_top"


def sync_investments() -> list[str]:
    """
    Keep the pots in step with the flags: a new "invest_" flag opens one
    at its stake, "cash_out_" pays it out and clears both flags, and a
    pot with no flag is forgotten. Returns the news for players.
    """

    flags = database.get_character()["flags"]
    saved = database.get_investments()
    used: list[str] = []
    news: list[str] = []

    for pot, data in POTS.items():
        invest, cash_out = f"{INVEST_PREFIX}{pot}", f"{CASH_OUT_PREFIX}{pot}"

        if cash_out in flags:
            used.append(f"-{cash_out}")

            if invest in flags:
                value = round(saved.get(pot, data["stake"]))
                used.append(f"-{invest}")
                database.update_character({"money": value})
                database.drop_investment(pot)
                news.append(
                    f"{data['emoji']} {data['name']}: you took out {value} money "
                    f"(you put in {data['stake']})."
                )

                # Not the savings account: waiting long enough would always do it.
                if data["high"] > data["low"] and value >= data["stake"] * TIMES_STAKE_TO_SELL_HIGH:
                    used.append(SOLD_HIGH)
        elif invest not in flags:
            if pot in saved:
                database.drop_investment(pot)
        elif pot not in saved:
            database.set_investment(pot, data["stake"])

    if used:
        flags = database.get_character()["flags"]
        database.set_character(flags=apply_flag_changes(flags, used))

    return news


def update_investments() -> list[str]:
    """A night for every pot: its value moves, and a crash is news."""

    news = sync_investments()
    saved = database.get_investments()

    for pot, value in saved.items():
        data = POTS.get(pot)

        if data is None:
            continue

        change = data["low"]

        if data["high"] > data["low"]:
            change = random.uniform(data["low"], data["high"])

        value *= 1 + change

        if data["crash_chance"] and random.random() < data["crash_chance"]:
            value *= 1 - CRASH_LOSS
            news.append(
                f"{data['emoji']} {data['name']} has crashed! It's now worth {round(value)} money."
            )

        database.set_investment(pot, min(value, data["stake"] * MOST_TIMES_STAKE))

    return news


def investments_text() -> str | None:
    """What's invested and what it's worth, in a line for the status (None if nothing)."""

    saved = database.get_investments()
    parts = [
        f"{data['emoji']} {data['name']}: worth {round(saved[pot])} (put in {data['stake']})"
        for pot, data in POTS.items()
        if pot in saved
    ]

    return " • ".join(parts) if parts else None
