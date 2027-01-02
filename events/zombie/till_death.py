# A zombie's marriage vows.

EVENT = {
    "id": "zombie_till_death",
    "title": "Till Death",
    "description": "{partner} has the wedding certificate out and a highlighter. 'It says till death,' they say. 'I'm only asking if we're still married.'",
    "forms": ["zombie"],
    "weight": 3,
    "conditions": {
        "partner": "married",
    },
    "options": [
        {
            "label": "Renew your vows",
            "description": "Undeath do us part.",
            "critical_failure": "Your ring finger drops off at the altar.",
            "failure": "You groan through the whole speech.",
            "mild_failure": "It's a short, damp ceremony.",
            "mild_success": "You both say yes again.",
            "success": "A lovely day. {partner} cries, and so does your eye.",
            "critical_success": "The new vows are so good that the whole town wants them.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Say it doesn't count",
            "key": "call_it_a_technicality",
            "description": "You're still here.",
            "critical_failure": "{partner} agrees, says the marriage was one too, and has moved out by teatime.",
            "failure": "A frosty week follows.",
            "mild_failure": "They want it in writing.",
            "mild_success": "Fair enough, they say.",
            "success": "They laugh so much that the question's forgotten.",
            "critical_success": "They never much cared for the small details. Or for noses.",
            "checks": {
                "intelligence": 1,
            },
            "critical_failure_sets": {
                "partner": "single",
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
    ],
}
