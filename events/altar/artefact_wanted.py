# Grizelda wants the artefact.

EVENT = {
    "id": "altar_artefact_wanted",
    "title": "She's Seen It",
    "description": "There's a small stone statue on your doorstep that wasn't there before. Its arms are folded and it's looking past you, at the thing you made when you were in that strange mood.",
    "faction": None,
    "weight": 3,
    "conditions": {
        "artefacts": {
            "min": 1,
        },
    },
    "options": [
        {
            "label": "Hand it over",
            "description": "She has asked, in her way.",
            "critical_failure": "You drop it on her foot. She takes it anyway.",
            "failure": "She takes it and complains about the wrapping.",
            "mild_failure": "She takes it without a word.",
            "mild_success": "A short nod. From her, that's a huge thank you.",
            "success": "She's so pleased that your luck turns at once.",
            "critical_success": "She cries one stone tear and says it's just the damp. For once, she will remember you for something good.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-artefact_any"],
                "rep": {
                    "goddess": "+3",
                },
            },
            "failure_sets": {
                "flags": ["-artefact_any"],
                "rep": {
                    "goddess": "+1",
                },
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Say it's not for sale",
            "description": "Politely, through the letterbox.",
            "critical_failure": "She has a very long memory and starts using it at once.",
            "failure": "Your toast lands butter side down for a week.",
            "mild_failure": "She waits on the step all night.",
            "mild_success": "She leaves, sniffing.",
            "success": "She likes how bold you are.",
            "critical_success": "She's never been refused so charmingly and lets it go.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "rep": {
                    "goddess": "-1",
                },
            },
            "failure_sets": {
                "rep": {
                    "goddess": "-2",
                },
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
