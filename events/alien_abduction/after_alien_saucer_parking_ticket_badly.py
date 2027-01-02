# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_saucer_parking_ticket [alien_abduction/saucer_parking_ticket.py]: add_a_second_ticket on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows alien_saucer_parking_ticket, when "add_a_second_ticket" went badly.

EVENT = {
    "id": "after_alien_saucer_parking_ticket_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_saucer_parking_ticket",
        "option": "add_a_second_ticket",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Parking Court",
    "description": "Your ticket on that saucer only brought you more paperwork. Now you're called to **a parking court**, held on three deckchairs under a floating light.",
    "options": [
        {
            "label": "Argue your case",
            "description": "You may not block my drive",
            "critical_success": "Your speech about your drive moves the judges to tears. They make the other side pay your costs.",
            "success": "They rule that the space in front of your house is yours. Case closed.",
            "mild_success": "They agree about your drive but not about your tone.",
            "mild_failure": "They stop to look up the word 'kerb' and never quite finish.",
            "failure": "They rule that your drive is now parking for visitors.",
            "critical_failure": "You're found guilty of parking your own house too close to their saucer, and fined.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Plead guilty and pay",
            "description": "Just make it stop",
            "critical_success": "They're so surprised by this that they pay you back double and let you park anywhere for life.",
            "success": "You pay a small fee. They seem pleased, and so does your calendar.",
            "mild_success": "You pay, and are given change in strange shapes you can't spend.",
            "mild_failure": "The fee goes up while you're counting it out.",
            "failure": "They won't take your money, only your time.",
            "critical_failure": "You pay twice, and the second receipt says 'Why?'",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Bring biscuits",
            "description": "Justice runs on biscuits",
            "critical_success": "The whole court changes sides by the second packet. You're put in charge of your own stretch of road.",
            "success": "The case is dropped somewhere around the crumbs.",
            "mild_success": "They take the biscuits and halve the matter.",
            "mild_failure": "They say the biscuits are a bribe and keep them as evidence.",
            "failure": "One of them turns out to be allergic to custard.",
            "critical_failure": "The deckchair collapses while you're serving and takes the chairman with it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_success": "-XS", "success": "-XS"},
        },
    ],
}
