# The Aerial on the Roof

EVENT = {
    "id": "radio_aerial",
    "stages": ["young_adult", "adult"],
    "title": "The Aerial on the Roof",
    "description": "Puddle FM has gone fuzzy. The aerial on the carpet shop roof is leaning, and the only person at the station who fixes things has a bad knee.",
    "options": [
        {
            "label": "Climb up and straighten it",
            "description": "The ladder is mostly sound.",
            "critical_success": "Crystal clear reception as far as the coast. The town cheers you down and the station pays you.",
            "success": "Fixed. You get a fee and a warm feeling.",
            "mild_success": "Better, though it now picks up baby monitors.",
            "mild_failure": "You straighten it the wrong way.",
            "failure": "You slip, grab the gutter and take it with you.",
            "critical_failure": "You go off the roof into the carpet shop's skip, holding the aerial.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "money": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -25,
            },
            "money_lost": {
                "failure": "-S",
            },
            "deadly": "Died so that Puddle FM radio could be heard as far as the bypass.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_endless_rope",
                                "option": "climb_to_the_very_top",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After the school rope, a carpet shop roof is nothing. Fixed. You get a fee and a warm feeling.",
                    "failure": "You reach for the gutter like it's the school rope. It isn't, and it comes with you.",
                },
            ],
        },
        {
            "label": "Wrap it in kitchen foil",
            "description": "From the ground, with a broom.",
            "critical_success": "Reception so strong that the station picks up tomorrow's forecast.",
            "success": "It works. Nobody knows why.",
            "mild_success": "A bit better on one side of the street.",
            "mild_failure": "The foil blows into a tree.",
            "failure": "Every radio in town now plays the carpet shop's baby monitor.",
            "critical_failure": "The foil attracts something that hums. You go indoors.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "rep": {
                    "appliances": "+1",
                },
            },
        },
        {
            "label": "Stand there as a human aerial",
            "description": "Arms out.",
            "critical_success": "The signal is flawless whenever you're near. The station presents you with a golden coat hanger.",
            "success": "It works for the whole of the afternoon show.",
            "mild_success": "It works only if you stand on one leg.",
            "mild_failure": "You make it worse.",
            "failure": "You can hear the weather report for ships in your teeth.",
            "critical_failure": "You can't stop receiving. You've known the cricket score ever since.",
            "critical_failure_effects": {"stress": 30},
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
