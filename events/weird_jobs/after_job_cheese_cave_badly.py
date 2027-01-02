# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_cheese_cave [weird_jobs/cheese_cave.py]: sing_them_lullabies on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_cheese_cave, when "sing_them_lullabies" went badly.

EVENT = {
    "id": "after_job_cheese_cave_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_cheese_cave",
        "option": "sing_them_lullabies",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "You Made It, You Eat It",
    "description": "Your lullabies in the cheese cave did not go to plan. Now Gwen has sent round **a wheel from that very batch**, with a label: 'You made it. You can eat it.'\n\nIt's giving off a faint, restless hum.",
    "options": [
        {
            "label": "Eat it bravely",
            "description": "Crackers at the ready.",
            "critical_success": "It's the most extraordinary cheese ever made. You tell Gwen, and she pays you handsomely for the discovery.",
            "success": "Odd, but delicious. You feel oddly pleased with yourself.",
            "mild_success": "A strange taste that you start to like, a little.",
            "mild_failure": "It tastes of being awake at four in the morning.",
            "failure": "Your stomach hums all night.",
            "critical_failure": "You're ill for two days and can still hear it.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -20, "stress": "+S"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+L"},
        },
        {
            "label": "Sell it as rare",
            "description": "Handmade. Musical. Rare.",
            "critical_success": "A food critic calls it brave, and people offer huge amounts of money for it.",
            "success": "A man in a fancy scarf gives you a good price.",
            "mild_success": "You sell half, at a discount.",
            "mild_failure": "Nobody will buy a cheese that hums.",
            "failure": "It hums rudely at a customer, who wants money for it.",
            "critical_failure": "It clears the whole market, and you're charged for the lost trade.",
            "effects": {"money": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Read it a story",
            "description": "No singing this time.",
            "critical_success": "It falls into a deep, happy sleep and turns into something wonderful. Gwen writes to say she was wrong about you.",
            "success": "The humming stops. Peace.",
            "mild_success": "It sleeps, but keeps waking up.",
            "mild_failure": "It wants another, and another.",
            "failure": "You doze off with your face in it.",
            "critical_failure": "Your story is too exciting and it starts to roll.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
    ],
}
