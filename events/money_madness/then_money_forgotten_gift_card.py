# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_money_forgotten_gift_card [money_madness/after_money_forgotten_gift_card.py]: give_them_space on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_money_forgotten_gift_card, when "give_them_space" went badly.

EVENT = {
    "id": "then_money_forgotten_gift_card",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_money_forgotten_gift_card",
        "option": "give_them_space",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Across the Room",
    "description": "You gave your friend some space, but it only made things worse. Now you are both at **the same birthday party**, and there is one free chair, next to theirs.",
    "options": [
        {
            "label": "Sit down and talk",
            "description": "No more unsent messages",
            "critical_success": "You talk until the candles are out, and end up closer than before.",
            "success": "A proper sorry, and they accept it.",
            "mild_success": "It's awkward, but they start to be friendlier.",
            "mild_failure": "You open with the gift card again.",
            "failure": "They move their chair.",
            "critical_failure": "The argument is so loud that everyone forgets the cake.",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Win them at the games",
            "description": "Acting games fix everything",
            "critical_success": "Your team of two is unbeatable, you scoop the prize envelope and you're hugging by the end.",
            "success": "A good game and a shared laugh.",
            "mild_success": "They high-five you without thinking.",
            "mild_failure": "They refuse to guess anything you mime.",
            "failure": "You act out 'regret' and they think it's a film.",
            "critical_failure": "You wave your arms into the dessert bowl and owe the host a new one.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Slip home early",
            "description": "Another day",
            "critical_success": "They catch you at the gate, say they've missed you and walk you home with chips.",
            "success": "A quiet escape, and a text arrives: 'you all right?'",
            "mild_success": "You leave with a slice of cake and some regret.",
            "mild_failure": "They see you climbing over the recycling.",
            "failure": "Everyone asks them why you left.",
            "critical_failure": "Your coat takes the whole rack down on your way out.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
