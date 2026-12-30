# Old Mabel

EVENT = {
    "id": "folk_faces_appliances",
    "weight": 0.6,
    "faction": "appliances",
    "title": "Old Mabel",
    "description": "Old Mabel, the washing machine at the launderette, rumbles that she hasn't seen you in ages.",
    "options": [
        {
            "label": "Tell her your news",
            "description": "Sociable.",
            "critical_success": "She listens on a gentle cycle and gives excellent advice.",
            "success": "A soothing chat.",
            "mild_success": "A spin of agreement.",
            "mild_failure": "She talks over you.",
            "failure": "She floods a little.",
            "critical_failure": "She tells the dryers everything.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Unblock her filter",
            "description": "Useful.",
            "critical_success": "She pays you in every coin she has ever kept.",
            "success": "She sighs happily.",
            "mild_success": "Better.",
            "mild_failure": "A single grim sock.",
            "failure": "You pull the wrong thing.",
            "critical_failure": "Suds to the ceiling.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
