# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_penny_floor [money_madness/penny_floor.py]: persuade_the_manager on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_penny_floor, when "persuade_the_manager" went badly.

EVENT = {
    "id": "after_money_penny_floor_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_penny_floor",
        "option": "persuade_the_manager",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Terms and Conditions",
    "description": "You tried to **persuade the manager** of the penny bank and got nowhere. A letter from the bank now announces an open evening: anyone, even the banned, may have one more go at the floor.",
    "options": [
        {
            "label": "Bring a better tool",
            "description": "Come prepared",
            "critical_success": "Your heated paint scraper lifts pennies like petals. You go home rich and clinking.",
            "success": "You prise up a good heap and the manager has to honour it.",
            "mild_success": "You get eleven pounds and a blister.",
            "mild_failure": "You get one penny, bent.",
            "failure": "Your tool snaps and you skin your knuckles.",
            "critical_failure": "You crack a floor tile and are charged for the whole square.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ask to see the small print",
            "description": "Every gimmick has some",
            "critical_success": "Clause nine says loose pennies may be swept by the public. There are thousands, and you have a broom.",
            "success": "You find a rule that entitles you to a decent goodwill payment.",
            "mild_success": "You find a rule entitling you to a biscuit.",
            "mild_failure": "The print is so small you go home with a headache.",
            "failure": "You agree to something while pointing and now have a savings account with a fee.",
            "critical_failure": "Clause two bans reading the clauses. You're fined.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Just enjoy the nibbles",
            "description": "Free crackers, no crowbar",
            "critical_success": "You eat splendidly, charm the guests and leave with a raffle win.",
            "success": "A nice evening watching other people suffer over pennies.",
            "mild_success": "The crackers run out early.",
            "mild_failure": "The manager remembers you and follows you with his eyes.",
            "failure": "You drop a drink and it sticks you to the floor.",
            "critical_failure": "You lean on a display jar and shatter it in front of everyone.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
