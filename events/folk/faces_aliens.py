# Uncle Plorp's Stall

EVENT = {
    "id": "folk_faces_aliens",
    "weight": 0.6,
    "title": "Uncle Plorp's Stall",
    "description": "Uncle Plorp, the alien who sells things by the bus stop, waves you over. Vimsy says he's nobody's uncle.",
    "options": [
        {
            "label": "Ask how business is",
            "description": "Sociable.",
            "critical_success": "He gives you a free gadget that butters toast from across the room.",
            "success": "A long, happy chat about other people.",
            "mild_success": "A short chat.",
            "mild_failure": "He talks about VAT, a shop tax.",
            "failure": "He sells you the same leaflet twice.",
            "critical_failure": "The stall takes off with your hat.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Help him with a form",
            "description": "Useful.",
            "critical_success": "You finish it and are thanked by the whole mothership.",
            "success": "Form filed.",
            "mild_success": "Nearly right.",
            "mild_failure": "Wrong colour of pen.",
            "failure": "You tick 'invasion'.",
            "critical_failure": "Head office sends forty more.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
