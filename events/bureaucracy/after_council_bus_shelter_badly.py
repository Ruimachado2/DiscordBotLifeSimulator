# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_bus_shelter [bureaucracy/council_bus_shelter.py]: ring_the_town_hall on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_bus_shelter, when "ring_the_town_hall" went badly.

EVENT = {
    "id": "after_council_bus_shelter_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_bus_shelter",
        "option": "ring_the_town_hall",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Stop That Fends for Itself",
    "description": "Your call to the town hall about the bus shelter did no good at all. The people at your stop have decided to **sort it out themselves**, starting with you.",
    "options": [
        {
            "label": "Share the umbrellas",
            "key": "run_a_brolly_rota",
            "description": "Share what you've got",
            "critical_success": "Your rota is so well run that nobody gets a drop on them all week. Someone brings you a pie.",
            "success": "Everyone stays mostly dry. Friendships are formed.",
            "mild_success": "It works, apart from the person on Thursdays.",
            "mild_failure": "You're on umbrella duty far more than anyone.",
            "failure": "A gust takes all the umbrellas at once.",
            "critical_failure": "The rota causes a feud that splits the queue into two queues.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15, "health": "-XS"},
            "checks": {"social": 1},
            "conduct": "kind",
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Build a shelter",
            "description": "Pallets and a shower curtain",
            "critical_success": "It's better than the old one. It has a bookshelf. The bus driver stops just to admire it.",
            "success": "It keeps the rain off. Mostly from the right direction.",
            "mild_success": "It's dry inside if you crouch.",
            "mild_failure": "It blows forty yards up the road.",
            "failure": "The curtain wraps itself round a passing cyclist.",
            "critical_failure": "The council notices it at once, and fines you for building without permission.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Walk to the next one",
            "description": "Exercise is free",
            "critical_success": "The next stop has a heated bench and a tea urn. You never look back.",
            "success": "A pleasant stroll and a dry seat at the end.",
            "mild_success": "You get there as the bus pulls away, but the next one's quick.",
            "mild_failure": "The next stop has been moved too.",
            "failure": "You get soaked and the bus passes you half way.",
            "critical_failure": "You walk all the way home by accident, the long way, through a bog.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
        },
    ],
}
