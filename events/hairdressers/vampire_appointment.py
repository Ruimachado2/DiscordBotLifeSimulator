# No Mirrors, Please

EVENT = {
    "id": "hair_vampire_appointment",
    "stages": ["young_adult", "adult", "senior"],
    "title": "No Mirrors, Please",
    "description": "You're waiting your turn when a very pale gentleman asks the barber how he looks. The barber, sweating, hands you the comb and says you have honest eyes.",
    "options": [
        {
            "label": "Give an honest opinion",
            "description": "Tell him about the sticky-up bit.",
            "critical_success": "Nobody has been honest with him since 1871. He gives you an antique coin and his lasting goodwill.",
            "success": "He thanks you gravely and lets you flatten the sticky-up bit.",
            "mild_success": "He accepts it, a little stiffly.",
            "mild_failure": "He asks you to say it again, slower, while standing closer.",
            "failure": "He is deeply offended and sweeps out, though the door makes him wait.",
            "critical_failure": "He writes your name in a little black book and underlines it twice.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "sets": {
                "rep": {
                    "vampires": "+1",
                }
            },
            "failure_sets": {
                "rep": {
                    "vampires": "-1",
                }
            },
            "money_gained": {"critical_success": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Lie beautifully",
            "description": "Say he looks sixty years younger.",
            "critical_success": "He's so charmed that he recommends you to every well-dressed stranger in town.",
            "success": "He preens. The barber mouths a silent thank you.",
            "mild_success": "He believes most of it.",
            "mild_failure": "He asks for details and you describe the wrong side of his head.",
            "failure": "He knows. They always know.",
            "critical_failure": "He invites himself round to hear more, and you say 'of course' before you can stop yourself. It's a very long evening.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "sets": {
                "rep": {
                    "vampires": "+1",
                }
            },
            "failure_sets": {
                "rep": {
                    "vampires": "-1",
                }
            },
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Suggest a painted portrait",
            "description": "Then he can check for himself.",
            "critical_success": "He adores the idea and commissions one on the spot, with you as art director.",
            "success": "He thinks it's very sensible and tips you for the thought.",
            "mild_success": "He'll think about it, over the next hundred years.",
            "mild_failure": "The last portrait, it turns out, is a sore subject.",
            "failure": "He asks you to paint it. You produce a sort of worried egg.",
            "critical_failure": "Your worried egg is hung in the window, with your name under it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
