# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_overdue_book_fine [bureaucracy/overdue_book_fine.py]: ignore_the_letter on a loss (in 2 to 6 days)
# --- End of story links ---

# Ignoring the library didn't work.

EVENT = {
    "id": "hedge_librarian",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "admin_overdue_book_fine",
        "option": "ignore_the_letter",
        "in_days": [2, 6],
        "outcome": "loss",
    },
    "title": "The Return Visit",
    "description": "The library has not forgotten about 'Advanced Hedge Law'. A **very small librarian** has brought a folding chair and a flask, and says there is no hurry at all.",
    "options": [
        {
            "label": "Invite them in",
            "description": "Surrender nicely.",
            "critical_success": "Over tea they cancel your fine, and recommend you for a paid job reading to the returns trolley.",
            "success": "A lovely chat. The fine is halved and paid in biscuits.",
            "mild_success": "They stay for one cup.",
            "mild_failure": "They stay for supper.",
            "failure": "They stay the week.",
            "critical_failure": "They catalogue your shelves, find four more overdue books and empty your purse for the fines.",
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": -120},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Pay whatever it takes",
            "description": "Make it stop.",
            "critical_success": "The cashbox sticks and gives you back more than you put in. The librarian says rules are rules.",
            "success": "Paid. The chair folds up at once.",
            "mild_success": "Paid, with a small extra charge.",
            "mild_failure": "It costs more than you thought.",
            "failure": "You pay and they stay, to collect the extra charges.",
            "critical_failure": "You pay for the wrong book.",
            "money_lost": {
                "success": "-M",
                "mild_success": "-M",
                "mild_failure": "-L",
                "failure": "-L",
                "critical_failure": "-XL",
            },
            "money_gained": {"critical_success": "+M"},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Sneak out the back",
            "description": "Over the fence.",
            "critical_success": "You land in a skip holding the very book. It's returned by teatime, and you get a reward for finding it.",
            "success": "You get clean away, and they give up.",
            "mild_success": "You get away for the afternoon.",
            "mild_failure": "You're seen on the fence.",
            "failure": "You tear your trousers in front of the librarian.",
            "critical_failure": "There's another librarian in the back garden.",
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "effects": {"fitness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
