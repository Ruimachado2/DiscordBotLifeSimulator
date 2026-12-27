# Dripping in Waltz Time

EVENT = {
    "id": "diy_dripping_tap",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Dripping in Waltz Time",
    "description": "A tap has been dripping for a week. Last night you realised it's dripping in waltz time.",
    "options": [
        {
            "label": "Fix it with a spanner",
            "description": "How complicated is a tap?",
            "critical_success": "One quarter turn and silence. You're so pleased that you go round fixing things nobody asked you to.",
            "success": "Drip gone. You stand with your hands on your hips.",
            "mild_success": "It now drips in a slower tempo.",
            "mild_failure": "You get sprayed from an unexpected direction.",
            "failure": "The tap comes off in your hand.",
            "critical_failure": "The kitchen floods and a plumber charges you double for laughing.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-L"},
            "sets": {"flags": ["mood_smug"]},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Dance to it",
            "description": "One two three.",
            "critical_success": "You waltz so beautifully that the tap, moved, stops of its own accord and never drips again.",
            "success": "A lovely evening with an excellent partner.",
            "mild_success": "You dance until it changes to something with five beats.",
            "mild_failure": "You slip in the puddle.",
            "failure": "The downstairs pipes join in and someone bangs on the wall.",
            "critical_failure": "You can't stop. It's been four hours. The tap is showing off.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
        },
        {
            "label": "Put a sponge under it",
            "description": "Silence, not solutions.",
            "critical_success": "The sponge is so happy in its work that the whole kitchen gleams.",
            "success": "Blissful quiet.",
            "mild_success": "Quiet, until the sponge is full.",
            "mild_failure": "The sponge goes green.",
            "failure": "The tap moves its aim.",
            "critical_failure": "The tap learns to drip louder, on the saucepan lid.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
        {
            "label": "Use the washer from aisle nine",
            "description": "It's been in your pocket since.",
            "critical_success": "A perfect fit. The tap is so grateful that it runs hot first time, every time, for a week.",
            "success": "In it goes, and the waltz ends.",
            "mild_success": "It very nearly fits. The waltz becomes a polka.",
            "mild_failure": "The washer goes down the plughole.",
            "failure": "Wrong size, wrong tap and, now, wet ceiling.",
            "critical_failure": "The man in the brown apron is at the door to tell you that wasn't what it was for, with a bill.",
            "conditions": {
                "happened": [
                    {
                        "event": "diy_hardware_aisle",
                        "option": "ask_the_man_in_the_apron",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
