# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_kebab_oracle [food_disasters/kebab_oracle.py]: ask_for_no_sauce on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_kebab_oracle, when "ask_for_no_sauce" went well.

EVENT = {
    "id": "after_food_kebab_oracle_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_kebab_oracle",
        "option": "ask_for_no_sauce",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
    ],
    "title": "Fortune Unwritten",
    "description": "Since you turned down the kebab van's sauces, your future appears to have gone blank. Your horoscope this week is **an empty white box**, and your fortune cookie contains a very small, very clean slip of paper.",
    "options": [
        {
            "label": "Write your own",
            "description": "Fill in the blank with something bold.",
            "critical_success": "You write 'a brilliant week' and it is one, right down to the money in your old coat.",
            "success": "You write something sensible and it mostly happens.",
            "mild_success": "You write 'biscuits' and get biscuits.",
            "mild_failure": "Your pen runs out after 'you will'.",
            "failure": "You write something too ambitious and feel watched all week.",
            "critical_failure": "You misspell it, and spend seven days meeting a great many geese.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Enjoy not knowing",
            "description": "No plans, no prophecies, just go.",
            "critical_success": "You say yes to everything and have the best weekend of your life.",
            "success": "A free and easy week, full of small surprises.",
            "mild_success": "Nice, but without much of a plan.",
            "mild_failure": "You can't decide what to have for tea for three days.",
            "failure": "You miss something you didn't know was happening.",
            "critical_failure": "With nothing foretold, you walk into every lamp post in town.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
        },
        {
            "label": "Go looking for the van",
            "description": "Ask the man to fill it back in.",
            "critical_success": "You find him in the fog. He says blank is the luckiest of all and won't take a penny for the chips.",
            "success": "He shrugs kindly and gives you a chip.",
            "mild_success": "He says come back when you're less tidy.",
            "mild_failure": "The van is nowhere and you miss the last bus.",
            "failure": "You buy an expensive kebab from the wrong van.",
            "critical_failure": "You wander the fog till dawn and come home with a cold and no chips.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
