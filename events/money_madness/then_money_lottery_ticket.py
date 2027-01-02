# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_money_lottery_ticket [money_madness/after_money_lottery_ticket.py]: ask_them_about_their_lucky_numbers on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_money_lottery_ticket, when "ask_them_about_their_lucky_numbers" went badly.

EVENT = {
    "id": "then_money_lottery_ticket",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_money_lottery_ticket",
        "option": "ask_them_about_their_lucky_numbers",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Pigeon's Apology",
    "description": "Their lucky numbers did you no good at all. The stranger has turned up looking sorry, with the pigeon, to offer you **a free private lesson in luck**.",
    "options": [
        {
            "label": "Give the pigeon one more go",
            "description": "It might get it right this time",
            "critical_success": "The pigeon pecks with total certainty, and your scratchcard comes up gloriously.",
            "success": "A small win, and much cooing.",
            "mild_success": "You win your stake back.",
            "mild_failure": "The pigeon chooses nothing and naps.",
            "failure": "The pigeon chooses, confidently, wrongly.",
            "critical_failure": "You bet everything on the pigeon and it flies off.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+L", "success": "+S", "mild_success": "+XS"},
            "money_lost": {
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Take them for a cuppa",
            "description": "Forget the numbers",
            "critical_success": "It's a lovely afternoon, they insist on paying and you go home feeling lucky anyway.",
            "success": "A good chat with a kind, odd person.",
            "mild_success": "Pleasant, with a lot about millet.",
            "mild_failure": "They talk about sevens until closing.",
            "failure": "The pigeon gets into the sugar.",
            "critical_failure": "The pigeon causes such havoc that you're both barred.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Swear off numbers",
            "description": "A clean break",
            "critical_success": "You feel so free that you spend the week on long walks and have never felt better.",
            "success": "They respect that and shake your hand.",
            "mild_success": "They agree, and only mention eleven once.",
            "mild_failure": "They write your lucky number on your gate.",
            "failure": "The pigeon looks hurt.",
            "critical_failure": "They tell you three bad things that will happen to you, outside the shop.",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
