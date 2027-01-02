# A zombie's meltdown.

EVENT = {
    "id": "meltdown_lost_head",
    "title": "You've Lost Your Head",
    "description": "MELTDOWN. You shook it in frustration and it came clean off. It's rolling down the high street, still complaining.",
    "meltdown": True,
    "no_tokens": True,
    "forms": ["zombie"],
    "weight": 3,
    "conditions": {},
    "options": [
        {
            "label": "Chase it",
            "description": "Without looking, obviously.",
            "critical_failure": "You bring home a turnip by mistake and wear it all day.",
            "failure": "You run into a lamp post. It runs on.",
            "mild_failure": "A dog gets there first.",
            "mild_success": "You follow the swearing and find it.",
            "success": "You pick it up without even stopping. Oddly relaxing.",
            "critical_success": "Head back on, facing the right way, and the whole rage has rolled out of it.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Sit down and wait",
            "description": "It'll calm down eventually.",
            "critical_failure": "Someone takes it to lost property, three towns away.",
            "failure": "It's kicked about by children.",
            "mild_failure": "You wait all night in the drizzle.",
            "mild_success": "A neighbour brings it back.",
            "success": "It rolls home, looking a bit ashamed.",
            "critical_success": "The quiet is so lovely that you both feel reborn.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": 15,
                "social": "-S",
            },
        },
    ],
}
