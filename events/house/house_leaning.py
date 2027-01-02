# Subsidence, played small.

EVENT = {
    "id": "house_leaning",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "home_owner",
        ],
    },
    "once": True,
    "weight": 0.7,
    "title": "The Lean",
    "description": "A marble put down in your hall rolls steadily towards the pub. So does the sofa. Your house is leaning.",
    "options": [
        {
            "label": "Have it surveyed",
            "description": "Find out the worst.",
            "critical_success": "Not only is it fine, the lean makes it a protected local wonder.",
            "success": "Nothing serious: old houses lean a bit.",
            "mild_success": "It's settling. He charges you to say it will stop.",
            "mild_failure": "He says 'keep an eye on it' and bills you for the eye.",
            "failure": "The report is forty pages and every one says 'oh dear'.",
            "critical_failure": "The surveyor leans too far while measuring, sues and wins every penny you have.",
            "effects": {
                "money": "-S",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "critical_failure_effects": {"money": "=0"},
        },
        {
            "label": "Prop it up with timber",
            "description": "Do it yourself.",
            "critical_success": "The house stands straighter than it ever has. Neighbours ask for advice.",
            "success": "A sturdy job. The marble stays put.",
            "mild_success": "It stops leaning. You climb out of a window for a week.",
            "mild_failure": "It holds, but you can't open the front door.",
            "failure": "The timber bends, creaks and gives up.",
            "critical_failure": "You prop up the wrong side. The house takes this as permission, leans all the way over and sits down on you.",
            "effects": {
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "money": "-S",
            },
            "checks": {
                "intelligence": 1,
                "fitness": 1,
            },
            "deadly": "Sat on by their own leaning house",
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Saw the table legs to match",
            "description": "Get used to it.",
            "critical_success": "Visitors love it. You start charging for the tour.",
            "success": "Perfectly level. You barely notice any more.",
            "mild_success": "Level enough, if you sit on the uphill side.",
            "mild_failure": "The table is level. The chairs aren't.",
            "failure": "No two legs are now the same length.",
            "critical_failure": "You cut the wrong legs. Dinner is on a ski slope, and you buy a new table.",
            "effects": {
                "happiness": "+S",
            },
            "money_lost": {"critical_failure": -90},
            "money_gained": {
                "critical_success": "+M",
            },
        },
    ],
}
