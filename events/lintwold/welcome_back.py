# Dust and Old Friends

EVENT = {
    "id": "lintwold_welcome_back",
    "place": "lintwold",
    "weight": 10,
    "conditions": {"flags": ["return_visit"], "days_away": {"max": 2}},
    "title": "Dust and Old Friends",
    "description": "A moth looks up from its knitting and says it kept your place.",
    "options": [
        {
            "label": "Sit and catch up",
            "description": "Plenty of time.",
            "critical_success": "Hours of gentle gossip and a new scarf.",
            "success": "A cosy chat.",
            "mild_success": "A short chat.",
            "mild_failure": "You sit on the knitting.",
            "failure": "You sneeze so hard that the moth flies a very long way.",
            "critical_failure": "You unravel a year of knitting with one button.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Explore somewhere new",
            "description": "Off you go.",
            "critical_success": "You find a meadow made of velvet linings.",
            "success": "A pleasant wander.",
            "mild_success": "More coats.",
            "mild_failure": "You walk in a circle.",
            "failure": "You lose a sock.",
            "critical_failure": "You fall into the pocket of an enormous overcoat.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
