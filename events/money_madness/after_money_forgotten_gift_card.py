# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_forgotten_gift_card [money_madness/forgotten_gift_card.py]: give_it_to_a_friend on a loss (in 2 to 8 days)
# May book:
#   then_money_forgotten_gift_card [money_madness/then_money_forgotten_gift_card.py]: give_them_space on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_forgotten_gift_card, when "give_it_to_a_friend" went badly.

EVENT = {
    "id": "after_money_forgotten_gift_card",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_forgotten_gift_card",
        "option": "give_it_to_a_friend",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Regift Returns",
    "description": "Giving your friend that old gift card went down **very badly indeed**. A few days have passed, and they still haven't said a word to you.",
    "options": [
        {
            "label": "Say sorry with a proper present",
            "description": "Chosen by you, for them, this time.",
            "critical_success": "Your present is so thoughtful that they hug you and take back every word.",
            "success": "They like it, and you are friends again.",
            "mild_success": "They say thank you and check it for old tags.",
            "mild_failure": "They ask who gave it to you first.",
            "failure": "You buy something they already own two of.",
            "critical_failure": "The present smashes in your arms on their doorstep.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Make a joke of it",
            "description": "If you laugh first, perhaps they will.",
            "critical_success": "They laugh until they cry, and it becomes your best shared story.",
            "success": "A snort, a grin, and all is well.",
            "mild_success": "A very small smile. You'll take it.",
            "mild_failure": "They wait politely for the funny bit.",
            "failure": "They do not find it funny, and say so.",
            "critical_failure": "The joke is passed round and comes out much worse than you told it.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Give them space",
            "description": "It will all be forgotten soon. Probably.",
            "critical_success": "A week of quiet does wonders, and they turn up with chips as if nothing happened.",
            "success": "They text you a picture of a dog. Peace.",
            "mild_success": "They nod at you in the street. Progress.",
            "mild_failure": "You spend the week composing messages you don't send.",
            "failure": "They take your silence as a second insult.",
            "critical_failure": "You hear they've had a party, with everyone.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
