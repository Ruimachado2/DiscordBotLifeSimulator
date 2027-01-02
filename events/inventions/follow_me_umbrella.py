# The Follow-Me Umbrella

EVENT = {
    "id": "invent_follow_me_umbrella",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Follow-Me Umbrella",
    "description": (
        "You have built an umbrella that hovers above your head and follows you around, using two "
        "propellers, a motion sensor and what you suspect is somebody's old toaster.\n\n"
        "It is raining. The umbrella is on the doorstep, humming. It looks eager, in the way "
        "a very small helicopter can."
    ),
    "options": [
        {
            "label": "Take it for a walk",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "reporter": "met",
                        },
                    },
                    "success": "You stay dry. {reporter} the reporter gets soaked while he photographs your 'flying royal umbrella'.",
                    "failure": "It follows {reporter} the reporter instead. He takes this as proof of everything.",
                },
            ],
            "description": "Real-world testing.",
            "critical_success": "The umbrella follows you perfectly through the high street, shielding everyone nearby. The shops hand out free tea in thanks.",
            "success": "You stay dry all the way to the shops, and a small child waves as you pass. It's a triumph.",
            "mild_success": "It works but keeps drifting over to the neighbour. You stay mostly dry.",
            "mild_failure": "It follows you but loses interest in bridges. You get a bit wet.",
            "failure": "It follows a stranger instead, and you end up trailing the two of them through town.",
            "critical_failure": "It follows a passing bus for three miles and you never see it again. You are very wet.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Pitch it to a shop",
            "description": "There's money in dryness.",
            "critical_success": "A high street chain orders a thousand umbrellas and calls it 'the future of rain'. Your name is on the box.",
            "success": "The shop orders a small batch and you make a tidy profit. The buyer is wet but impressed.",
            "mild_success": "They like it, but want it to be cheaper, quieter and less like a helicopter.",
            "mild_failure": "The demo takes off through their window and out of the car park.",
            "failure": "The shopkeeper calls it a 'flying accident waiting to happen' and shows you the door.",
            "critical_failure": "The umbrella knocks over a display of crockery. The bill is yours.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-M"},
            "money_lost": {"critical_failure": -130},
        },
        {
            "label": "Fix the propellers",
            "description": "A bit more work won't hurt.",
            "critical_success": "You rebuild it so well it hovers silently and follows by scent. It also folds into a pocket.",
            "success": "The propellers sing sweetly and the umbrella hovers steadily. You are quietly proud.",
            "mild_success": "It is quieter but now only follows you on the left side.",
            "mild_failure": "It is more stable but has begun to hum a tune. A rude one.",
            "failure": "It hovers perfectly, upside down, collecting rain for you to keep.",
            "critical_failure": "You switch it on without the casing. The umbrella lifts you, the chair and a small curtain straight out of the window and lets go somewhere above the church. It comes home alone.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"money": "-S"},
            "deadly": "Chopped off balance by a keen umbrella",
        },
        {
            "label": "Use a normal umbrella",
            "description": "Sometimes simple is best.",
            "critical_success": "You use a normal umbrella and find a lost ten-pound note under a bush on the way. Simple pleasures win.",
            "success": "You stay dry and the umbrella behaves perfectly. It doesn't even hum.",
            "mild_success": "A bit of wind turns it inside out, but you stay mostly dry.",
            "mild_failure": "It is a very old umbrella and a bit of its metal frame pokes you in the ear.",
            "failure": "It collapses at the worst moment and the flying one watches from the window, smugly.",
            "critical_failure": "The wind takes it, you chase it down the street and the neighbour's dog keeps it.",
            "checks": {"stress": -1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": 10},
        },
    ],
}
