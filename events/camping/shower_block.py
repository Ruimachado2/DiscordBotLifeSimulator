# Two Minutes of Hot Water

EVENT = {
    "id": "camp_shower_block",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Two Minutes of Hot Water",
    "description": "The shower block takes tokens. You have one token, a great deal of mud and a queue of nine behind you in flip-flops.",
    "options": [
        {
            "label": "Speed wash",
            "description": "Hair, armpits, out.",
            "critical_success": "Ninety seconds, spotless. The queue applauds and someone asks for coaching.",
            "success": "Washed and out with seconds to spare. You've never felt so efficient.",
            "mild_success": "Mostly clean. One leg will have to wait for another day.",
            "mild_failure": "The water stops with your head full of shampoo.",
            "failure": "You drop the soap, chase it under the door and meet the queue without a towel.",
            "critical_failure": "You slip, pull down the curtain and take the whole block's plumbing with you. That's on your account.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "health": "+S",
                "happiness": "+S",
            },
            "money_lost": {"critical_failure": -70},
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Take your sweet time",
            "description": "The token is yours.",
            "critical_success": "The meter jams in your favour. You emerge an hour later, pink and reborn.",
            "success": "You enjoy every drop and ignore every knock.",
            "mild_success": "Lovely, until the last thirty seconds turn to ice.",
            "mild_failure": "The queue starts a slow handclap, and it gets into your head.",
            "failure": "The queue votes to take your clothes off the hook.",
            "critical_failure": "You're still in there when the warden unlocks the door with his special spoon. Everyone sees.",
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "social": "-S",
            },
            "failure_sets": {
                "flags": ["mood_humiliated"],
            },
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Swim in the stream instead",
            "description": "Free, natural, freezing.",
            "critical_success": "You find a sun-warmed pool full of polite frogs and come out looking ten years fresher.",
            "success": "Bracing! You feel you could wrestle a tractor.",
            "mild_success": "Cold, weedy and technically a wash.",
            "mild_failure": "You come out dirtier than you went in.",
            "failure": "A frog takes offence at your technique and you're splashed out of the stream.",
            "critical_failure": "The current takes your towel, your clothes and your shoes to the next village, then takes you over the mill wheel. It goes round three times with you on it. The campsite adds a sign.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_frozen_pond",
                                "option": "walk_to_the_duck",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "After the duck and that ice, a stream is a warm bath. You feel you could wrestle a tractor.",
                    "failure": "You tell the frogs you've been in colder. A frog takes offence and splashes you out.",
                },
            ],
            "deadly": "Went for a dip and kept going",
        },
    ],
}
