# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_bowling_shoes [dating_disasters/bowling_shoes.py]: ask_to_swap_for_a_smaller_pair on a win (in 2 to 8 days)
# --- End of story links ---

# Follows date_bowling_shoes, when "ask_to_swap_for_a_smaller_pair" went well.

EVENT = {
    "id": "after_date_bowling_shoes",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_bowling_shoes",
        "option": "ask_to_swap_for_a_smaller_pair",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": "single"},
    "title": "The Shoe That Came Home",
    "description": "You asked the counter lad for shoes that fit, and you got them. Tonight you find **one bowling shoe** in your bag, and a message from the alley: the league final can't start without it.",
    "options": [
        {
            "label": "Race it back",
            "description": "Run like the final depends on it.",
            "critical_success": "You burst in just in time. The whole league cheers and votes you a free year of bowling and a cash reward.",
            "success": "You make it, the final starts and you're given chips.",
            "mild_success": "You arrive at half time. They've been bowling in socks.",
            "mild_failure": "You bring it to the wrong alley.",
            "failure": "You drop it in a puddle on the way.",
            "critical_failure": "You skid down lane four and take out the trophy table.",
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Negotiate",
            "description": "You hold the only shoe.",
            "critical_success": "They offer cash, chips and your name on the board. You accept all three.",
            "success": "Free games for a month. A fair trade.",
            "mild_success": "A voucher for one small drink.",
            "mild_failure": "They call your bluff and use a slipper.",
            "failure": "The whole league turns up at your door.",
            "critical_failure": "You're fined for shoe kidnapping.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "selfish",
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Join the final",
            "description": "Turn up wearing it.",
            "critical_success": "Wearing one bowling shoe and one slipper, you roll a perfect frame and win the thing.",
            "success": "They're a player short. You do rather well.",
            "mild_success": "You score twelve and have a lovely time.",
            "mild_failure": "Every ball goes in the gutter.",
            "failure": "Your finger gets stuck in the ball.",
            "critical_failure": "You let go late and the ball goes through the snack counter.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
