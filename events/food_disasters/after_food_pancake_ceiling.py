# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_pancake_ceiling [food_disasters/pancake_ceiling.py]: leave_it_up_as_a_trophy on a win (in 2 to 8 days)
# May book:
#   then_food_pancake_ceiling [food_disasters/then_food_pancake_ceiling.py]: give_guided_tours on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_pancake_ceiling, when "leave_it_up_as_a_trophy" went well.

EVENT = {
    "id": "after_food_pancake_ceiling",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_pancake_ceiling",
        "option": "leave_it_up_as_a_trophy",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Pancake Pilgrims",
    "description": "You **left the pancake on the ceiling**, and it is still up there. A small coach has pulled up outside. The driver asks if this is where 'the Golden One' can be viewed.",
    "options": [
        {
            "label": "Give guided tours",
            "description": "Step this way.",
            "critical_success": "Your tour is so grand that one visitor cries and the tips pile up in a saucer.",
            "success": "A lovely afternoon of looking up together.",
            "mild_success": "They look, they nod, they use your toilet.",
            "mild_failure": "One asks if that is all. It is all.",
            "failure": "Someone tries to touch it with an umbrella.",
            "critical_failure": "Thirty people crowd in, something gets broken and the pancake does not even look sorry.",
            "effects": {"social": "+M", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Charge for admission",
            "description": "Art is not free.",
            "critical_success": "The queue goes round the corner and a gallery asks about a loan.",
            "success": "A steady trickle of coins and craning necks.",
            "mild_success": "Two pay. The rest peer through the window.",
            "mild_failure": "They say they have seen better on a ceiling in Muddle Junction.",
            "failure": "The neighbours complain about the coach.",
            "critical_failure": "The pancake falls during the paid viewing and every ticket must be refunded, plus one hat.",
            "effects": {"money": "+M"},
            "failure_effects": {"social": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Take it down at last",
            "description": "A dignified farewell.",
            "critical_success": "You lower it gently to applause. The pilgrims say it was the finest ending they ever saw.",
            "success": "It comes down in one piece. The coach leaves, satisfied enough.",
            "mild_success": "It comes down in bits. People take a bit each.",
            "mild_failure": "The pilgrims weep and blame you.",
            "failure": "It will not come down, and now they are watching you try.",
            "critical_failure": "It drops onto the leading pilgrim, who declares themselves chosen and will not leave.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
