# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_geese_bus_shelter [geese/after_geese_bus_shelter.py]: make_room_for_them on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_geese_bus_shelter, when "make_room_for_them" went badly.

EVENT = {
    "id": "then_geese_bus_shelter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_geese_bus_shelter",
        "option": "make_room_for_them",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Plaque",
    "description": "Your **kindness at the bus shelter** did not end well for you. This morning there's a small brass plaque on it: TAKEN FOR THE POND. A goose is polishing it.",
    "options": [
        {
            "label": "Lodge a complaint",
            "description": "The council should hear this.",
            "critical_success": "The council sides with you completely, removes the plaque and gives you a month of free bus rides.",
            "success": "A man with a screwdriver takes it down.",
            "mild_success": "They agree it's irregular and will look at it by spring.",
            "mild_failure": "There's a form, and the goose has already filled it in.",
            "failure": "The council says the pond has friends in high places.",
            "critical_failure": "The geese see the letter and follow you to every stop in town.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"council": "+1", "geese": "-1"},
                "success": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Ask to be on the plaque too",
            "description": "If you can't beat them.",
            "critical_success": "They add your name in smaller letters and save you the dry end for ever.",
            "success": "You're listed as a tolerated passenger.",
            "mild_success": "You're added in chalk.",
            "mild_failure": "They want a fee for the lettering.",
            "failure": "They add your name under 'not welcome'.",
            "critical_failure": "The goose takes it as mockery and you're driven out into the road.",
            "effects": {"social": "+S", "intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"social": 1},
            "money_lost": {"mild_failure": "-S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Walk to the next stop",
            "description": "Some battles aren't worth the rain.",
            "critical_success": "The next stop is dry, empty and has a warm bench. You never go back.",
            "success": "A brisk walk and a quiet wait.",
            "mild_success": "You get there damp but dignified.",
            "mild_failure": "The bus goes past while you're between stops.",
            "failure": "A lorry goes through the only puddle.",
            "critical_failure": "The next stop has a plaque too.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
