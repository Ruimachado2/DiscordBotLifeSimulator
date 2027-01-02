# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_duvet_cover [home_life/duvet_cover.py]: sleep_under_a_blanket_instead on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows home_duvet_cover, when "sleep_under_a_blanket_instead" went badly.

EVENT = {
    "id": "after_home_duvet_cover",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_duvet_cover",
        "option": "sleep_under_a_blanket_instead",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Duvet's Revenge",
    "description": "The blanket was a poor replacement, and you know it. A few nights later the duvet is still on the floor beside its empty cover, **looking smugger than ever**. Tonight it's going to be colder.",
    "options": [
        {
            "label": "Have the rematch",
            "description": "Person against bedding",
            "critical_success": "You flip it on in one move, like a chef with a pancake. The duvet is humbled.",
            "success": "A hard fight, a clean win and a warm night.",
            "mild_success": "It's on, diagonally.",
            "mild_failure": "Round one goes to the duvet.",
            "failure": "You get the duvet into a pillowcase by some error and can't get it out.",
            "critical_failure": "You wrestle so hard that you knock the good lamp off the table, and the table off its legs. Both are past saving.",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": -90},
        },
        {
            "label": "Buy a coverless one",
            "description": "Surrender, with money",
            "critical_success": "It's a cloud. It's on sale. You sleep very deeply all week.",
            "success": "Warm, simple and no corners.",
            "mild_success": "It's fine, though slightly crackly.",
            "mild_failure": "It's a single duvet. It is far too small for you.",
            "failure": "It sheds feathers everywhere.",
            "critical_failure": "It arrives vacuum packed, bursts open and knocks over the bedside table.",
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-M",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Sleep on top of it",
            "description": "No cover and no shame",
            "critical_success": "It's the comfiest nest you've ever made. You wake glowing and tell nobody.",
            "success": "Surprisingly cosy. The duvet seems confused.",
            "mild_success": "Warm on one side.",
            "mild_failure": "It slides off the bed in the night, taking you.",
            "failure": "A button on the mattress leaves a print you'll have till lunch.",
            "critical_failure": "You wake under the bed with a cold and no idea.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"health": 1},
        },
    ],
}
