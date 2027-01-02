# The Forecast Gets Personal

EVENT = {
    "id": "wx_forecast_about_you",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Forecast Gets Personal",
    "description": "The evening forecast finishes the south coast, pauses and says: 'And for {name}, outbreaks of bad luck by mid-morning, clearing later. Possibly.'",
    "options": [
        {
            "label": "Prepare for the worst",
            "description": "Helmet, flask, spare socks.",
            "critical_success": "The bad luck arrives, finds you fully equipped and leaves you its wallet on the way out.",
            "success": "Nothing gets through. You feel magnificently organised.",
            "mild_success": "Only the minor disasters get in.",
            "mild_failure": "Your flask leaks over your spare socks.",
            "failure": "You're carrying so much that you get stuck in a doorway.",
            "critical_failure": "The helmet attracts lightning. A very large bolt, exactly as forecast, with your name in it.",
            "deadly": "Struck by the lightning they'd dressed up for",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
                "health": -15,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_big_hailstone",
                                "option": "shelter_and_wait",
                                "outcome": "critical_success",
                            }
                        ]
                    },
                    "success": "You follow the retired weatherman's diagrams to the letter. Nothing gets through.",
                    "failure": "You've packed for every diagram at once and get stuck in a doorway.",
                },
            ],
        },
        {
            "label": "Write to the television people",
            "description": "You want a correction.",
            "critical_success": "They apologise on air, forecast you a week of marvels and send a hamper.",
            "success": "You get a signed letter and an improved outlook.",
            "mild_success": "They move you to 'sunny spells', though they're not happy about it.",
            "mild_failure": "They add a yellow warning with your name on.",
            "failure": "Next night they show your house on the map with a skull.",
            "critical_failure": "You're now a regular feature. Strangers cross the road in case it's catching.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": 20,
                "social": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_forecast_about_you",
                                "option": "write_to_the_television_people",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "Your second letter does it. You get a signed reply and an improved outlook.",
                    "failure": "They've kept your first letter. Next night they show your house on the map with a skull.",
                },
            ],
        },
        {
            "label": "Stay in bed until lunch",
            "description": "It can't get you there.",
            "critical_success": "It passes overhead, gives up and you sleep the best sleep of your life.",
            "success": "You get up at noon, not hurt at all and very pleased with yourself.",
            "mild_success": "A spider drops on you, but that's all.",
            "mild_failure": "The bad luck waits until lunch.",
            "failure": "The ceiling drips on your face all morning.",
            "critical_failure": "The bed collapses. It's going to need a new one of those.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
                "health": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {"critical_failure": -100},
        },
    ],
}
