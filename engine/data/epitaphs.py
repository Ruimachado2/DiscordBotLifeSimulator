"""
Epitaphs: when a life ends the community votes on one from
EPITAPH_CHOICES candidates: up to two that fit this life (a test on the
character and the life record, and a text), the rest from
GENERIC_EPITAPHS. Texts can use {name}, {partner}, {lover}, {age},
{children} and {pets}. The engine uses these (engine/lives.py).
"""

from collections.abc import Callable

from ..types import Character, LifeRecord

EPITAPHS: list[tuple[Callable[[Character, LifeRecord], bool], str]] = [
    # The life's ambition.
    (lambda c, life: "fulfilled_fortune" in c["flags"], "Couldn't take it with them. Did ask."),
    (lambda c, life: "fulfilled_family" in c["flags"], "There was always room at the table."),
    (
        lambda c, life: "fulfilled_town" in c["flags"],
        "The town is one smaller. It feels like more.",
    ),
    (lambda c, life: "fulfilled_weird" in c["flags"], "Found out. Wouldn't say."),
    (lambda c, life: "fulfilled_adventure" in c["flags"], "Gone on ahead to look at the view."),
    # Creatures.
    (lambda c, life: "was_vampire" in c["flags"], "Bit off more than they could chew."),
    (lambda c, life: "was_vampire" in c["flags"], "Avoided garlic. Couldn't avoid everything."),
    (lambda c, life: "was_werewolf" in c["flags"], "Howled at their last moon."),
    (lambda c, life: "was_frog" in c["flags"], "Once a frog. Kissed and never forgot it."),
    (lambda c, life: "was_zombie" in c["flags"], "Died twice. Counting it as a win."),
    (lambda c, life: "was_ghost" in c["flags"], "Has done this before. Knows the way."),
    (lambda c, life: "was_robot" in c["flags"], "Have you tried turning them off and on again?"),
    (lambda c, life: "was_gnome" in c["flags"], "Out standing in their field."),
    (lambda c, life: "was_portrait" in c["flags"], "Always looked good in a frame."),
    # Family.
    (lambda c, life: c["partner"] == "married", "Loved by {partner}, tolerated by everyone else."),
    (lambda c, life: c["lovers"] >= 2, "Loved by many. On a strict rota."),
    (
        lambda c, life: c["lovers"] >= 1 and c["partner"] != "single",
        "{partner} and {lover} finally met. At the funeral.",
    ),
    (lambda c, life: c["children"] >= 3, "{children} kids. Zero regrets. Some regrets."),
    (lambda c, life: c["children"] >= 1, "Survived parenthood. Mostly."),
    (lambda c, life: c["pets"] >= 2, "The pets were in charge the whole time."),
    (lambda c, life: c["pets"] >= 1, "{pet} will miss the treats."),
    # How it ended.
    (lambda c, life: "old age" in (c["cause_of_death"] or ""), "Went peacefully. Eventually."),
    (
        lambda c, life: "stress" in (c["cause_of_death"] or "").lower(),
        "Finally, some peace and quiet.",
    ),
    (
        lambda c, life: "community chose" in (c["cause_of_death"] or ""),
        "Should have voted differently.",
    ),
    (
        lambda c, life: "community chose" in (c["cause_of_death"] or ""),
        "It seemed like a good idea at the time.",
    ),
    # Age.
    (lambda c, life: c["age"] < 25, "Lived fast. Very fast. Too fast."),
    (lambda c, life: c["age"] >= 90, "Outlived everyone's expectations, including their own."),
    (lambda c, life: c["age"] >= 100, "Refused to leave the party."),
    # Stats.
    (lambda c, life: c["money"] >= 1000, "Couldn't take it with them. Tried anyway."),
    (lambda c, life: c["money"] < 0, "Still owes everyone money."),
    (lambda c, life: c["intelligence"] >= 80, "Knew everything except when to stop."),
    (lambda c, life: c["social"] >= 80, "Never met a stranger. Or a quiet evening."),
    (lambda c, life: c["happiness"] >= 80, "Smiled through all of it."),
    (lambda c, life: c["happiness"] <= 25, "Never really got the hang of it."),
    (lambda c, life: c["stress"] >= 70, "Worried about this exact moment for years."),
    (lambda c, life: len(life["achievements"]) >= 5, "Collected achievements like stamps."),
]

# Epitaphs that fit anyone, used when too few of the above fit.
GENERIC_EPITAPHS = [
    "They tried their best. You didn't always help.",
    "Here lies {name}. Ask the community what happened.",
    "Gone, but not forgotten. Well, partly forgotten.",
    "Lived to {age}, mostly by accident.",
    "Do not disturb. Seriously.",
]

# How many epitaphs the community chooses between.
EPITAPH_CHOICES = 3
