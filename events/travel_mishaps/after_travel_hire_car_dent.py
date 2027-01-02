# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_hire_car_dent [travel_mishaps/hire_car_dent.py]: walk_away_briskly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows travel_hire_car_dent, when "walk_away_briskly" went badly.

EVENT = {
    "id": "after_travel_hire_car_dent",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_hire_car_dent",
        "option": "walk_away_briskly",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"experiences": ["driving"]},
    "title": "The Full Report",
    "description": "You tried **walking away from the dented hire car**, and the man with the tablet did not let it drop. He has now produced a report: forty-four pages, ring bound, with photographs of your departing back.",
    "options": [
        {
            "label": "Go through it page by page",
            "description": "Find the flaw.",
            "critical_success": "On page thirty you find the dent photographed a week before you arrived. They pay you for the bother.",
            "success": "You find an error and the whole thing is dropped.",
            "mild_success": "You get him to cross out the photo of your shoes.",
            "mild_failure": "You agree to something on page twelve without noticing.",
            "failure": "You discover there's a volume two.",
            "critical_failure": "You correct his spelling, and he charges you for proofreading.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-S", "failure": "-M", "critical_failure": "-M"},
        },
        {
            "label": "Pay and shake his hand",
            "description": "End it like grown-ups.",
            "critical_success": "He's so moved that he gives you most of it back and a model car.",
            "success": "You pay, he bows, and it's over.",
            "mild_success": "It's paid. He keeps the photographs.",
            "mild_failure": "He adds a handshake fee.",
            "failure": "You pay, and then he finds page forty-five.",
            "critical_failure": "He frames your payment, then bills you for the frame, the nail, the wall and his time, until there isn't a penny left.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-M",
                "mild_failure": "-M",
                "failure": "-M",
            },
            "critical_failure_effects": {"money": "=0"},
        },
        {
            "label": "Admire his work",
            "description": "Nobody has ever praised his tablet.",
            "critical_success": "He weeps. It's the first kind word since training, and he tears up the whole report.",
            "success": "He blushes and knocks off the charge.",
            "mild_success": "He's pleased, and only charges half.",
            "mild_failure": "He thinks you're only saying it to get something, and writes that down.",
            "failure": "He reads it aloud to you, all of it.",
            "critical_failure": "He writes a second report about you, and it's even longer.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-M",
                "critical_failure": "-M",
            },
        },
    ],
}
