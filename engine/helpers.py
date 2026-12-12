"""
Small helpers used all over the engine.
"""


def format_modifier(amount):
    return f"+{amount}" if amount >= 0 else str(amount)


def is_good(stat, amount):
    """Is this change good for the character? (Less stress is good.)"""

    return amount < 0 if stat == "stress" else amount > 0


def scale(effects, multiplier):
    return {
        stat: int(amount * multiplier)
        for stat, amount in effects.items()
        if int(amount * multiplier) != 0
    }


def merge(*changes):
    total = {}

    for change in changes:
        for stat, amount in change.items():
            total[stat] = total.get(stat, 0) + amount

    return {stat: amount for stat, amount in total.items() if amount}
