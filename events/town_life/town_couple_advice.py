EVENT = {
    "id": "town_couple_advice",
    "title": "Love Advice",
    "description": (
        "{couple_a} wants to do something special for {couple_b}, and for reasons nobody can explain has come to you."
    ),
    "conditions": {"town": {"couple": {"min": 1}}},
    "options": [
        {
            "label": "Plan it properly",
            "description": "Lanterns, a picnic, no accordion.",
            "critical_success": "It's so romantic that the whole street sighs, and you're thanked for weeks.",
            "success": "It goes beautifully.",
            "mild_success": "It goes nicely apart from the wasps.",
            "mild_failure": "The lanterns won't light.",
            "failure": "The picnic ends up in the duck pond.",
            "critical_failure": "The lanterns set light to the hedge and the romance continues in the back of a fire engine.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "standing": {"success": {"neighbours": "+1"}, "failure": {"neighbours": "-1"}},
        },
        {
            "label": "Say just be honest",
            "description": "Cheapest advice there is.",
            "critical_success": "It works so well that there's a tearful speech naming you.",
            "success": "It goes down very well.",
            "mild_success": "It goes down reasonably well.",
            "mild_failure": "The honesty includes a remark about their cooking.",
            "failure": "The honesty lasts far too long.",
            "critical_failure": "They're so honest that they have their first enormous row, and blame you.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
