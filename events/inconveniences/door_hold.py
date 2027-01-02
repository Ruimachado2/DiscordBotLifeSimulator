# Too early.

EVENT = {
    "id": "small_door_hold",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "The Long Jog",
    "description": "You held the door for a stranger who turns out to be very, very far away. They've started to jog. So has their shopping.",
    "options": [
        {
            "label": "Keep holding it",
            "description": "You're committed now.",
            "critical_failure": "They weren't coming to this door. They jog past. You're still holding it.",
            "failure": "They drop their eggs, and blame you.",
            "mild_failure": "They arrive out of breath and don't say thanks.",
            "mild_success": "A breathless 'thanks' as they pass.",
            "success": "They're delighted. You feel like a saint.",
            "critical_success": "It's someone very grateful with a spare cake.",
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": 15,
            },
            "conduct": "kind",
        },
        {
            "label": "Let it close and pretend you didn't see",
            "description": "You saw.",
            "critical_failure": "The door is glass. You keep eye contact the whole way.",
            "failure": "They catch the door, and you, at the lifts.",
            "mild_failure": "You hear a small, sad 'oh'.",
            "mild_success": "You slip away with only mild guilt.",
            "success": "They stop to tie a shoe. You're innocent.",
            "critical_success": "They turn off early, thrilled not to have had to run.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "conduct": "selfish",
        },
        {
            "label": "Jog over and help with the bags",
            "description": "Meet them halfway.",
            "critical_failure": "They think it's a mugging. The bags win.",
            "failure": "You trip. It's now your shopping on the floor too.",
            "mild_failure": "You carry the heavy one, a long way, the wrong way.",
            "mild_success": "Delivered, with sore arms.",
            "success": "A warm thank you, and someone new to say hello to.",
            "critical_success": "They insist on paying you in biscuits and ten pounds.",
            "effects": {
                "fitness": "+S",
                "social": "+M",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "kind",
        },
    ],
}
