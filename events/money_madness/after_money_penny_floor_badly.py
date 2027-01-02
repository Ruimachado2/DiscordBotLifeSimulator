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
    "description": "You tried to **persuade the manager** of the penny bank and got nowhere. Now a letter from the bank announces an open evening: anyone, even people who were banned, may have one more try at the floor.",
    "options": [
        {
            "label": "Bring a better tool",
            "description": "Come prepared",
            "critical_success": "Your heated paint scraper lifts the pennies very easily. You go home rich, with your pockets clinking.",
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
            "description": "Every special offer has some",
            "critical_success": "Rule nine says the public may sweep up loose pennies. There are thousands, and you have a broom.",
            "success": "You find a rule that entitles you to a decent goodwill payment.",
            "mild_success": "You find a rule entitling you to a biscuit.",
            "mild_failure": "The print is so small you go home with a headache.",
            "failure": "You agree to something while pointing at it, and now you have a savings account with a fee.",
            "critical_failure": "Rule two says you must not read the rules. You are fined.",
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
            "mild_failure": "The manager remembers you and watches you all evening.",
            "failure": "You drop a drink and it sticks you to the floor.",
            "critical_failure": "You lean on a display jar and shatter it in front of everyone.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
