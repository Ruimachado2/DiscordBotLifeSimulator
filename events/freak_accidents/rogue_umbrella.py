# A gust of wind turns a cheap umbrella into a hot-air balloon.

EVENT = {
    "id": "freak_rogue_umbrella",
    "title": "Gone With the Wind",
    "description": (
        "It's blowing a gale and {name} has just opened a very large golf umbrella. The wind "
        "gets underneath it. Your feet leave the pavement. Then your other foot does. You are "
        "now about a metre off the ground and rising, gently, towards the bypass.\n\n"
        "A pigeon flies past at eye level and looks concerned."
    ),
    "options": [
        {
            "label": "Hold on and steer",
            "description": "It's basically a parachute. Lean into it.",
            "critical_success": "You glide majestically across town and land on the town hall roof during a ribbon-cutting. Mayor {mayor} gives you the scissors.",
            "success": "You steer down gently onto a bouncy village green. Exhilarating, and you're on the front page.",
            "mild_success": "You come down in a garden, in a paddling pool, but softly.",
            "mild_failure": "You come down in a thorn bush, which you'll be picking out of yourself for days.",
            "failure": "The wind drops you onto a bus shelter from a worrying height.",
            "critical_failure": "The wind takes you higher, and higher, over the bypass, and then it stops.",
            "checks": {"fitness": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "standing": {"critical_success": {"council": "+1"}},
            "deadly": "Carried off by an umbrella over the bypass",
        },
        {
            "label": "Let go now",
            "description": "It's only a metre. Probably two by now.",
            "critical_success": "You drop and land on your feet like a cat. The umbrella sails off to bother someone in the next county.",
            "success": "You let go and land with a bump. Wet, but alive, and the umbrella is someone else's problem now.",
            "mild_success": "You let go and land on your bottom in a puddle. Fine, really.",
            "mild_failure": "You left it a bit late. You land on a parked car and twist your ankle.",
            "failure": "You left it far too late. It's a long way down and the pavement is very hard.",
            "critical_failure": "You let go at the exact moment you pass over the canal.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -25},
            "deadly": "Let go of an umbrella at the wrong moment",
        },
        {
            "label": "Close the umbrella",
            "description": "Press the button. Logic will prevail.",
            "critical_success": "You close it at exactly the right height and drop neatly into a café chair. Someone brings you a tea.",
            "success": "You fumble for the button and close it. You drop just a little way and stroll off.",
            "mild_success": "It half-closes and lowers you like a sad elevator. You land, a bit soggy.",
            "mild_failure": "The button's stuck. You float round the market twice before landing in the fish stall.",
            "failure": "It inverts and you come down hard on a bench.",
            "critical_failure": "You close it on your own fingers. You're still in the air. Then, briefly and painfully, you aren't.",
            "critical_failure_effects": {"health": -30, "stress": 25},
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Grab a lamp post as you pass",
            "description": "Anchor yourself and wait for the wind to drop.",
            "critical_success": "You hug the lamp post and the umbrella pulls you round it like a maypole. Children dance. It's lovely.",
            "success": "You grab the lamp post and hang on until the gust dies. Windswept, but grounded.",
            "mild_success": "You catch it with one hand and dangle for a bit. Undignified, but safe.",
            "mild_failure": "You catch it face first. You hold on, though.",
            "failure": "You miss the lamp post and hit the bus stop sign, which is less friendly.",
            "critical_failure": "You hang on so hard the lamp post bends, and the council sends you a bill.",
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15, "social": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_runaway_washing",
                                "option": "give_chase",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Having caught your own washing in mid-air, you pluck the lamp post as you pass and hang on until the gust dies.",
                    "failure": "This wind remembers the washing. You miss the lamp post and hit the bus stop sign.",
                },
            ],
        },
        {
            "label": "Web yourself to the church steeple",
            "description": "Finally, a use for the wrists.",
            "conditions": {"flags": ["spider_powers"]},
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -20},
            "critical_failure": "You web the weathercock. It comes with you, and now you're steering by it.",
            "failure": "The line catches the steeple, swings you round it twice and introduces you to the clock.",
            "mild_failure": "Your web misses and sticks to a passing van. You come down the hard way, a mile out of town.",
            "mild_success": "You swing to a stop against the vestry roof, a bit bumped. The umbrella goes on without you.",
            "success": "One flick of the wrist and you're anchored. You wind yourself down like a bucket in a well, umbrella and all.",
            "critical_success": "You swing down in a perfect arc and land on the pavement still holding the umbrella, bone dry. The vicar crosses himself.",
        },
    ],
}
