# The Snore from Pitch Nine

EVENT = {
    "id": "camp_pitch_nine_snorer",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Snore from Pitch Nine",
    "description": "Someone on pitch nine snores so hard that your tent walls move in and out. It has been four hours.",
    "options": [
        {
            "label": "Wake them gently",
            "description": "A small cough near the flap.",
            "critical_success": "They wake, apologise, and hand you a jar of their own honey and a pair of superb earplugs.",
            "success": "They roll onto their side and the night falls silent. Heaven.",
            "mild_success": "They stop for ten minutes. You use all ten.",
            "mild_failure": "They wake just enough to tell you about a dream, at length.",
            "failure": "They're furious, and now snoring on purpose.",
            "critical_failure": "You open the wrong tent and wake the warden, who was not the snorer and is now livid.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "health": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Snore back",
            "description": "Fight noise with noise.",
            "critical_success": "Your answering snore is so magnificent that pitch nine surrenders and leaves before breakfast.",
            "success": "You match rhythms and somehow cancel each other out.",
            "mild_success": "It's a draw. The rest of the field hates you both equally.",
            "mild_failure": "You hurt your throat.",
            "failure": "You summon two more snorers from further off. It's a choir now.",
            "critical_failure": "An owl mistakes you for a rival and attacks the tent.",
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -15,
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "friend_karaoke_slot",
                                "option": "give_it_everything",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The lungs that managed that power ballad find the snorer's key and cancel it out.",
                    "failure": "Your snore changes key in the last chorus. Two more snorers join in. It's a choir now.",
                },
            ],
        },
        {
            "label": "Lie there and get angry",
            "key": "lie_there_and_seethe",
            "description": "Count them. Hate each one.",
            "critical_success": "Somewhere around snore nine hundred you feel totally calm, and have a brilliant idea for a silent tent.",
            "success": "You find the rhythm soothing in the end and drift off.",
            "mild_success": "You get an hour, just before the birds.",
            "mild_failure": "You're awake to see the sun rise, and resent it too.",
            "failure": "By morning your eye is twitching in time with pitch nine.",
            "critical_failure": "You march over at dawn and shout at a tent that turns out to be empty. The snoring continues.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "intelligence": "+XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["mood_inspired"],
            },
        },
        {
            "label": "Move into the little tent",
            "description": "They did give it to you.",
            "conditions": {
                "happened": [
                    {
                        "event": "camp_five_spare_poles",
                        "option": "hand_them_over_and_help",
                        "outcome": "critical_success",
                    }
                ]
            },
            "critical_success": "You pitch it by the stream in two minutes and sleep until noon. Someone has left you a bacon roll.",
            "success": "Up it goes, far away. Silence, and every pole accounted for.",
            "mild_success": "It's a bit short for your feet, but it's quiet.",
            "mild_failure": "You can still hear them, faintly, in time with the flaps.",
            "failure": "One pole is missing. You wear the tent until morning.",
            "critical_failure": "You pitch it in the dark, on the edge of the pond.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
