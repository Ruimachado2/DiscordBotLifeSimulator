# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_round_up_savings [money_madness/round_up_savings.py]: move_the_pot_to_a_better_savings_account on high failure (in 3 to 9 days)
# --- End of story links ---

# The Golden Pheasant account turns out to have a pheasant.

EVENT = {
    "id": "money_golden_pheasant",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Your Bank Letter Has Arrived",
    "description": "You chose the Golden Pheasant bank account because you liked the name. This morning a real golden pheasant is standing on your doormat with your bank letter tied to one leg.\n\nThe letter says the extra money you earn is paid 'in things, not cash'. The pheasant looks at your sofa.",
    "after": {
        "event": "money_round_up_savings",
        "option": "move_the_pot_to_a_better_savings_account",
        "outcome": "failure",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Read the letter",
            "key": "read_the_statement",
            "description": "All eleven pages, with a claw mark on each.",
            "critical_success": "On page nine you find a reward that nobody has ever claimed. The pheasant bows and drops lots of coins from under its wing.",
            "success": "It adds up, just about, and there is a little more than you put in. The pheasant seems pleased for you.",
            "mild_success": "The numbers add up, but the extra money is four pence and a feather.",
            "mild_failure": "There is a monthly pheasant-keeping charge. You are keeping a pheasant.",
            "failure": "Halfway through, it eats the page with your balance on it.",
            "critical_failure": "You query a figure. The pheasant screams until you withdraw the query.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 300},
            "effects": {"money": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Close the account",
            "description": "Politely, to its face.",
            "critical_success": "The pheasant accepts your decision calmly and politely. It leaves your money, some extra and one beautiful tail feather.",
            "success": "Closed. Your money comes back, and the pheasant shows itself to the door.",
            "mild_success": "Closed, after a long goodbye.",
            "mild_failure": "You must tell them ninety days before you close. The pheasant will wait here.",
            "failure": "You say 'close' and it closes your front door, with you outside.",
            "critical_failure_effects": {"health": -25},
            "critical_failure": "It takes this very badly and goes for your ankles.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Take your extra money as things",
            "key": "take_your_interest_in_kind",
            "description": "Whatever those things turn out to be.",
            "critical_success": "Your extra payment is a solid gold egg cup. You did not know pheasants did that.",
            "success": "Your extra payment is a fine bag of seed and a very warm feeling.",
            "mild_success": "Your extra payment is seed. Just seed.",
            "mild_failure": "Your extra payment is a second, smaller pheasant, which leaves almost at once.",
            "failure": "Your extra payment is in your shoes. You don't want it.",
            "critical_failure": "The extras keep having extras. By evening there are nine pheasants.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
        },
    ],
}
