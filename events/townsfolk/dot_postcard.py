# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_dot_arrives [townsfolk/dot_arrives.py]: any option (in 10 to 25 days)
# --- End of story links ---

# Auntie Dot again.

EVENT = {
    "id": "town_dot_wedding",
    "followup_only": True,
    "once": True,
    "after": {"event": "town_dot_arrives", "in_days": [10, 25]},
    "title": "Dot Gets Engaged",
    "description": "**Auntie Dot** is getting engaged to a man she met at a bus stop. She'd like a speech from 'the family'. That seems to be you.",
    "options": [
        {
            "label": "Make the speech",
            "description": "Invent some memories.",
            "critical_success": "Your invented memories are so good that she remembers them too. She cries and tips you the cake money.",
            "success": "A lovely speech. Nobody checks.",
            "mild_success": "It goes fine until the dates.",
            "mild_failure": "You call the groom by the ferret's name.",
            "failure": "Somebody who really knows her stands up.",
            "critical_failure": "The engagement is off by the second paragraph.",
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Just dance",
            "description": "No speeches.",
            "critical_success": "You dance so well that the bus stop man's friends book you.",
            "success": "A grand night.",
            "mild_success": "A grand hour.",
            "mild_failure": "You tread on the ferret.",
            "failure": "You do something to your knee.",
            "critical_failure": "You bring down the trestle table and the cake.",
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Send a card",
            "description": "With love, from a distance.",
            "critical_success": "She frames it and posts you a slice of cake with a note wrapped round it: real money.",
            "success": "She's pleased.",
            "mild_success": "It arrives late.",
            "mild_failure": "You've sent a sympathy card.",
            "failure": "It goes to the wrong Dot.",
            "critical_failure": "She comes round to ask what you meant by it, and stays.",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
