# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_wilf_list [townsfolk/wilf_list.py]: any option (in 10 to 25 days)
# --- End of story links ---

# Cousin Wilf gets braver, or not.

EVENT = {
    "id": "town_wilf_diving",
    "followup_only": True,
    "once": True,
    "after": {"event": "town_wilf_list", "in_days": [10, 25]},
    "title": "The High Board",
    "description": "**Cousin Wilf** is at the top of the diving board at the baths, in armbands, and has been for two hours. Wilf asked for you by name.",
    "options": [
        {
            "label": "Climb up and jump together",
            "description": "Count of three.",
            "critical_success": "A perfect double splash. Wilf is a new person and gives you the savings Wilf was keeping for disasters.",
            "success": "You both jump. Wilf wants to go again.",
            "mild_success": "Wilf jumps after you, eventually.",
            "mild_failure": "You jump. Wilf doesn't.",
            "failure": "You land flat, and Wilf saw.",
            "critical_failure": "You both come down the ladder backwards, on top of the lifeguard.",
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -15},
            "critical_failure_effects": {"health": -35},
        },
        {
            "label": "Talk Wilf down the ladder",
            "description": "One rung at a time.",
            "critical_success": "Wilf comes down and adds you to the list of things that are all right.",
            "success": "Down safely, and grateful.",
            "mild_success": "Down, after an hour.",
            "mild_failure": "Wilf goes back up to check something.",
            "failure": "The baths close with you both up there.",
            "critical_failure": "Wilf decides to come down the quick way, with his eyes shut. You're at the bottom with your arms out. Wilf is completely fine and very sorry.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "deadly": "Flattened by Cousin Wilf",
        },
        {
            "label": "Shout that it's not that high",
            "description": "From the café.",
            "critical_success": "It works. Wilf jumps, comes up shouting with joy and buys you chips for a week.",
            "success": "Wilf jumps out of sheer annoyance.",
            "mild_success": "Wilf makes a cross little noise.",
            "mild_failure": "Wilf shouts back.",
            "failure": "The whole baths takes Wilf's side.",
            "critical_failure": "Wilf comes down, goes home and sends you a list about you.",
            "conduct": "selfish",
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
