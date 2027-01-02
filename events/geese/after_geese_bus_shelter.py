# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_bus_shelter [geese/bus_shelter.py]: ask_politely_if_you_may on a loss (in 2 to 8 days)
# May book:
#   then_geese_bus_shelter [geese/then_geese_bus_shelter.py]: make_room_for_them on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_bus_shelter, when "ask_politely_if_you_may" went badly.

EVENT = {
    "id": "after_geese_bus_shelter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_bus_shelter",
        "option": "ask_politely_if_you_may",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Rain at the Same Shelter",
    "description": "The geese would not have you in their shelter. It's pouring again, and this time **you got there first**. A very wet row of geese is looking at you.",
    "options": [
        {
            "label": "Make room for them",
            "description": "Be the bigger person.",
            "critical_success": "They are astonished by your manners and walk you home under their wings.",
            "success": "They file in and give you a solemn nod of thanks.",
            "mild_success": "They squeeze in. You are dry from the knees up.",
            "mild_failure": "They squeeze in and you squeeze out.",
            "failure": "They take a vote on whether your offer is sincere while you all get wet.",
            "critical_failure": "They move in, move you out and put up a sign.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
            },
        },
        {
            "label": "Hold a vote",
            "description": "See how they like it.",
            "critical_success": "You win by one goose, and they respect the procedure so much they applaud.",
            "success": "The motion passes: you keep the shelter and they keep their dignity.",
            "mild_success": "A tie. You share it, stiffly.",
            "mild_failure": "There are more geese than you, as you might have guessed.",
            "failure": "They dispute your right to call a vote, at length, in the rain.",
            "critical_failure": "They vote you out of the shelter and off the pavement.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Spread out",
            "description": "Leave no room for geese.",
            "critical_success": "You fill it so completely that they give up and admire your tactics, and the sun comes out for you.",
            "success": "You stay perfectly dry and they march off.",
            "mild_success": "You stay mostly dry, under a heavy stare.",
            "mild_failure": "One simply walks under your legs and others follow.",
            "failure": "They wait, watching, until you feel dreadful and leave.",
            "critical_failure": "Forty geese answer one honk, and you are carried out into a puddle.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "standing": {
                "critical_success": {"geese": "-1"},
                "success": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
    ],
}
