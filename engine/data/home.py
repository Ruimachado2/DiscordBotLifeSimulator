"""
Saving up, moving out and the parents' patience (engine/home.py).
"""

# A vote button for each thing: Discord allows 25, one of them "leave".
MAX_MENU_CHOICES = 24

# Buying the thing you saved up for feels this good.
SAVINGS_GOAL_JOY = 10

# The menus that sell things for money, so they can be saved up for.
MENUS_TO_SAVE_FOR = ("shop", "home")

# From this age, days spent living with the parents count against their
# patience (not while at university or away).
AGE_PARENTS_WANT_YOU_OUT = 19

# A character with a job, or paying board, tries their patience less.
PATIENCE_USED_PER_DAY_HELPING = 0.5

# Days of patience used to reach each step, and what happens then.
PARENT_HINT_DAYS = 20
PARENT_BOARD_DAYS = 45
PARENT_RULES_DAYS = 75
PARENT_LOCKS_DAYS = 110

# What the steps cost every day while still at home.
PARENT_BOARD_PER_DAY = 2
PARENT_RULES_TOLL_PER_DAY = {"happiness": -1, "stress": 1}

# A house costs less each day than renting.
MORTGAGE_PER_DAY = 4

PAYING_BOARD_FLAG = "paying_board"
HOME_OWNER_FLAG = "home_owner"

# (days, news, event booked for the next day)
PARENT_STEPS = [
    (
        PARENT_HINT_DAYS,
        "Your parents have started leaving flat listings on your pillow.",
        "home_parents_hints",
    ),
    (
        PARENT_BOARD_DAYS,
        f"Your parents now charge you board: **{PARENT_BOARD_PER_DAY} money a day**.",
        "home_parents_board",
    ),
    (
        PARENT_RULES_DAYS,
        "Your parents have introduced **house rules**. Living at home now wears you down.",
        "home_parents_rules",
    ),
]

PARENT_LOCKS_NEWS = "Your parents have **changed the locks**. You've moved into a shared flat."
PARENT_LOCKS_EVENT = "home_parents_locks"
