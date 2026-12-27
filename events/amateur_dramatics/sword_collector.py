# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_prop_sword [amateur_dramatics/prop_sword.py]: ask_about_the_hum on high success (in 5 to 14 days)
# --- End of story links ---

# The Man for the Sword

EVENT = {
    "id": "play_sword_collector",
    "title": "The Man for the Sword",
    "description": "A man who won't give a name is at your door. He has come for the sword. You don't have it, you tell him. He says that isn't what it tells him, and behind you something hums in the umbrella stand.",
    "after": {
        "event": "play_prop_sword",
        "option": "ask_about_the_hum",
        "outcome": "success",
        "in_days": [5, 14],
    },
    "once": True,
    "options": [
        {
            "label": "Hand it over",
            "description": "It's his.",
            "critical_success": "He bows, takes it and leaves a heavy old purse on the step 'for the board and lodging'.",
            "success": "Off it goes, humming happily.",
            "mild_success": "He takes it. The hum stays a day or two.",
            "mild_failure": "It won't let go of your sleeve.",
            "failure": "It takes your coat with it.",
            "critical_failure": "It takes you with it, as far as the duck pond.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+M"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Ask what it is",
            "description": "Again.",
            "critical_success": "He tells you. You can't repeat it, but you feel enormously wiser.",
            "success": "'On loan,' he says, 'from further up.' It's more than anyone else got.",
            "mild_success": "'A sword,' he says. You can't fault it.",
            "mild_failure": "He looks at you until you stop asking.",
            "failure": "The sword answers instead, at length, in a low key.",
            "critical_failure": "You understand a little of it and have to lie down for a day.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Offer him a baguette",
            "description": "A fair swap for the trouble.",
            "critical_success": "He's never been so charmed. He takes both and leaves a tip.",
            "success": "He accepts both, nods and goes.",
            "mild_success": "He takes the baguette and says he'll think about the sword.",
            "mild_failure": "He's gluten free.",
            "failure": "A goose gets the baguette on the step and it all becomes very loud.",
            "critical_failure": "He takes the baguette and leaves you the sword.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
