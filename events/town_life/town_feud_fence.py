EVENT = {
    "id": "town_feud_fence",
    "title": "Caught in the Middle",
    "description": (
        "{feud_a} and {feud_b} are glaring at each other from opposite pavements, and both have just noticed you."
    ),
    "conditions": {"town": {"feud": {"min": 1}}},
    "options": [
        {
            "label": "Make peace",
            "description": "Stand in the middle. Speak gently.",
            "critical_success": "They end up hugging and naming a bench after you.",
            "success": "They agree to nod at each other from now on.",
            "mild_success": "They agree to disagree, quietly.",
            "mild_failure": "They stop arguing with each other and start on you.",
            "failure": "Both of them now think you're on the other side.",
            "critical_failure": "Somebody picks you up and carries you out of the argument, which carries on.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"success": {"neighbours": "+1"}, "failure": {"neighbours": "-1"}},
        },
        {
            "label": "Cross the road",
            "description": "You've seen nothing.",
            "critical_success": "You slip away so smoothly that you find a fiver.",
            "success": "You get away completely.",
            "mild_success": "You get away with only a wave.",
            "mild_failure": "They see you hiding behind a very thin lamp post.",
            "failure": "They each come round later to tell you their side.",
            "critical_failure": "You cross straight into a bollard, and they pause their row to laugh together.",
            "money_gained": {"critical_success": "+XS"},
            "checks": {},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Order them to shake hands",
            "description": "You're Chief of the Street.",
            "critical_success": "They shake hands and find that neither can remember what it was about.",
            "success": "Orders are orders. They shake hands and swap plant cuttings.",
            "mild_success": "They shake, grimly, and go indoors.",
            "mild_failure": "They touch fingertips and call it done.",
            "failure": "They remind you, both at once, that they didn't vote for you.",
            "critical_failure": "They shake hands, then agree that the real problem is you.",
            "key": "member_chiefs_truce",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
