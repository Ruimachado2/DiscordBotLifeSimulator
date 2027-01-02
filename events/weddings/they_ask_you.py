# {partner} Has a Question

EVENT = {
    "id": "wed_they_ask_you",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "dating",
    },
    "weight": 4,
    "title": "{partner} Has a Question",
    "description": "{partner} has cooked your favourite, lit a candle and is now kneeling on a tea towel, looking terribly nervous.",
    "options": [
        {
            "label": "Say yes",
            "description": "Before they finish.",
            "critical_success": "You shout yes so joyfully that the neighbours come round with fizzy wine. The wedding is glorious.",
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
            "success": "You say yes. You're married within the month.",
            "mild_success": "You say yes through a mouthful. It counts, and so does the wedding that follows.",
            "mild_failure": "You say yes, but the candle catches the tea towel and they decide to ask again another day.",
            "failure": "The smoke alarm drowns you out. They take it as a no and put the ring away.",
            "critical_failure": "You're so nervous that you laugh and can't stop. They blow out the candle.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+XL",
                "stress": "-S",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Ask them back",
            "description": "A double proposal.",
            "critical_success": "You both had rings. You both cry. The wedding has twice as much of everything.",
            "success": "You kneel on the other half of the tea towel and you're married within weeks.",
            "mild_success": "It gets confusing about who's saying yes, but you end up married.",
            "mild_failure": "They think you're mocking them.",
            "failure": "The two of you bump heads kneeling down, and the evening ends with frozen peas.",
            "critical_failure": "As your ring, you offer a little metal washer from the drawer. It's not the moment.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Ask for a little time",
            "description": "It's a big one.",
            "critical_success": "They say take all the time you like, and mean it. You feel very loved.",
            "success": "They understand. You finish the meal happily.",
            "mild_success": "They understand, mostly.",
            "mild_failure": "The pudding is eaten in silence.",
            "failure": "They're hurt and do the washing up very loudly.",
            "critical_failure": "They take the candle, the ring and the good pan to bed.",
            "effects": {
                "stress": "-XS",
                "happiness": "+XS",
            },
            "checks": {
                "social": 1,
            },
            "conduct": "honest",
        },
        {
            "label": "Pretend not to notice the kneeling",
            "description": "Ask if they've dropped something.",
            "critical_success": "You're so convincing that they stand up relieved and admit they weren't ready either.",
            "success": "They laugh and save it for later.",
            "mild_success": "They narrow their eyes and get up.",
            "mild_failure": "'Yes,' they say coldly. 'My pride.'",
            "failure": "They see straight through you.",
            "critical_failure": "You help them look under the table for twenty minutes, and then they cry.",
            "effects": {
                "stress": "+XS",
                "happiness": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "conduct": "shifty",
        },
    ],
}
