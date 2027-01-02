# A Perfect Drying Day

EVENT = {
    "id": "wx_drying_day",
    "title": "A Perfect Drying Day",
    "description": "Warm, bright, with a steady breeze from the west: the finest drying day in living memory. The whole street can feel it.",
    "options": [
        {
            "label": "Wash absolutely everything",
            "description": "Curtains. Rugs. Hats.",
            "critical_success": "Every item dries in minutes, you find money in the wash and the street asks your secret.",
            "success": "A line of perfectly white washing. You sleep on sheets that smell of sky.",
            "mild_success": "Nearly all of it is dry by dusk.",
            "mild_failure": "The line snaps once.",
            "failure": "It rains the moment the last peg goes on.",
            "critical_failure": "The line, the post and the whole wet load come down on you.",
            "critical_failure_effects": {"health": -25},
            "effects": {
                "happiness": "+L",
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
                "stress": 20,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Rent out your line",
            "description": "Demand is high.",
            "critical_success": "You're booked all day and end up with pockets full of money.",
            "success": "You make a bit of money and lose no pegs.",
            "mild_success": "One customer pays in jam.",
            "mild_failure": "Their socks get mixed up.",
            "failure": "A red sock gets in with a neighbour's whites.",
            "critical_failure": "Every customer's washing goes over the fence into the mud.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "standing": {
                "failure": {
                    "neighbours": "-1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Fly a tea towel as a kite",
            "description": "Don't waste the wind.",
            "critical_success": "It soars so high the paper prints a picture and pays you for it.",
            "success": "Up it goes, red squares against the blue.",
            "mild_success": "It gets about as high as the shed.",
            "mild_failure": "It drags along the ground.",
            "failure": "It wraps round a chimney.",
            "critical_failure": "It takes you over the flower bed, face first.",
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -15,
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Lie on the grass instead",
            "description": "The washing can wait.",
            "critical_success": "The best nap of your life, and you wake with a four-leaf clover and a coin beside it.",
            "success": "Warm sun, soft grass, no duties.",
            "mild_success": "An ant has other ideas.",
            "mild_failure": "You catch the sun on one side only.",
            "failure": "You wake striped like a deckchair and sore.",
            "critical_failure": "You were lying in something.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "health": -15,
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
