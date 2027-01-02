# Welcome Aboard Again

EVENT = {
    "id": "endless_cruise_welcome_back",
    "place": "endless_cruise",
    "weight": 10,
    "conditions": {"flags": ["return_visit"], "days_away": {"max": 2}},
    "title": "Welcome Aboard Again",
    "description": "Florian has kept your deckchair warm, somehow.",
    "options": [
        {
            "label": "Head for the buffet",
            "description": "Old habits.",
            "critical_success": "A new buffet is named in your honour.",
            "success": "A magnificent plate.",
            "mild_success": "A fair helping.",
            "mild_failure": "The queue is long.",
            "failure": "You drop the lot.",
            "critical_failure": "You take down the chocolate fountain.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Take a turn on deck",
            "description": "Sea air.",
            "critical_success": "Dolphins, a sunset and a free cocktail.",
            "success": "A fresh, windy walk.",
            "mild_success": "A bit windy.",
            "mild_failure": "Your hat goes overboard.",
            "failure": "You slip by the pool.",
            "critical_failure": "You are swept into the aqua aerobics and can't leave.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
