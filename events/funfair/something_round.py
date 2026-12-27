# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_fortune_machine [funfair/fortune_machine.py]: ask_the_machine on a win (in 2 days)
# --- End of story links ---

# Something Round

EVENT = {
    "id": "fair_something_round",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Something Round",
    "description": (
        "The ticket from the glass box is still in your pocket, promising something round. "
        "This morning an enormous wheel of cheese is rolling down the high street towards you."
    ),
    "after": {
        "event": "fair_fortune_machine",
        "option": "ask_the_machine",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Catch it",
            "description": "This is clearly your destiny.",
            "critical_success": "You stop it with one hand. The cheese maker is so moved that he pays you a handsome reward and you are in the paper.",
            "success": "You catch it, staggering only slightly. The cheese maker presses a reward on you.",
            "mild_success": "You slow it down enough for someone else to stop it. You're given a crumbly corner.",
            "mild_failure": "It takes you along for a short distance. Destiny is heavy.",
            "failure": "It goes straight over your foot and carries on to the sea.",
            "critical_failure": "It flattens you and a flower stall. The florist wants paying.",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Step aside",
            "description": "A prophecy is not an order.",
            "critical_success": "The cheese stops politely beside you and falls over. Nobody else claims it.",
            "success": "You watch it go by and feel you have outwitted the future.",
            "mild_success": "It misses you and takes your shopping bag, which you get back.",
            "mild_failure": "It changes course to follow you for a street and a half.",
            "failure": "You step aside into a different round thing, namely a pond.",
            "critical_failure": "You step aside, it bounces off a bollard, and it finds you anyway.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
        },
        {
            "label": "Go and complain to her",
            "description": "She could have been clearer.",
            "critical_success": "She prints a full apology and a second ticket with tomorrow's raffle number on it. It wins.",
            "success": "She prints SORRY and looks it. You feel heard.",
            "mild_success": "She prints a shrug, which is better than nothing.",
            "mild_failure": "The blind is down and stays down.",
            "failure": "She prints I DID SAY ROUND.",
            "critical_failure": "She prints SOMETHING SQUARE IS COMING and won't say any more.",
            "money_gained": {"critical_success": "+S"},
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Send in {hench}",
            "description": "This is what they're for. Probably.",
            "critical_success": "{hench} rides the cheese to a perfect stop. The cheese maker pays you both and asks for a photo.",
            "success": "{hench} stops it dead. The cheese maker presses a reward on you, the management.",
            "mild_success": "{hench} steers it into a hedge, which counts.",
            "mild_failure": "{hench} runs beside it, giving updates.",
            "failure": "{hench} steps aside at the last moment, having thought about their wages.",
            "critical_failure": "{hench} redirects it expertly into the flower stall. The florist wants paying.",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"flags": ["has_henchperson"]},
        },
    ],
}
