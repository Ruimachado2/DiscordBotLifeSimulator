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
                "health": "-S",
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
            "label": "Lie there and seethe",
            "description": "Count them. Hate each one.",
            "critical_success": "Somewhere around snore nine hundred you reach total peace, and a brilliant idea for a silent tent.",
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
    ],
}
