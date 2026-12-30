# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_bus_shelter [bureaucracy/after_council_bus_shelter.py]: ask_for_it_outside_your_door on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_bus_shelter, when "ask_for_it_outside_your_door" went badly.

EVENT = {
    "id": "then_council_bus_shelter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_bus_shelter",
        "option": "ask_for_it_outside_your_door",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Who Owns a Bench",
    "description": "Your **bid to have the spare bench outside your own door** caused a fuss. Now a public meeting has been called on the question of who a bench belongs to, and you're item one.",
    "options": [
        {
            "label": "Say it belongs to everyone",
            "description": "A noble position, taken rather late.",
            "critical_success": "The room melts. The bench is placed at the end of the street with a plaque calling you generous.",
            "success": "People soften and the matter is dropped.",
            "mild_success": "They accept it, with a look.",
            "mild_failure": "Someone reads out your original request.",
            "failure": "They agree it's everyone's and want to keep it in your front garden.",
            "critical_failure": "You're made Bench Warden and must wipe it daily.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Argue your corner",
            "description": "Your legs. Your tea. Your case.",
            "critical_success": "Your speech on tired legs is so fine that they vote you a cushion too.",
            "success": "They see your point and allow you Sunday sitting.",
            "mild_success": "A compromise: you may sit near it.",
            "mild_failure": "Nobody is moved.",
            "failure": "The room boos, politely.",
            "critical_failure": "You're banned from all public seating for a fortnight.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Bring your own stool",
            "description": "Rise above it.",
            "critical_success": "Your stool is such a success that three neighbours join you with theirs. A new custom is born.",
            "success": "You sit contentedly, owing nobody.",
            "mild_success": "It's comfortable enough.",
            "mild_failure": "The stool is low and you can't get up.",
            "failure": "One leg comes off.",
            "critical_failure": "The meeting decides your stool needs a permit, with a fee.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
