# After Closing Time

EVENT = {
    "id": "swim_night_swim",
    "stages": ["young_adult", "adult", "senior"],
    "title": "After Closing Time",
    "description": "You've been in the steam room so long that they've locked up. The pool is dark, flat and entirely yours. Something has left wet footprints round the edge.",
    "options": [
        {
            "label": "Have a private swim",
            "description": "Nobody will know.",
            "critical_success": "The most peaceful hour of your life. You leave feeling like a new person, and the footprints wave you off.",
            "success": "Glorious. You float under the skylight and forget every worry.",
            "mild_success": "Lovely, until the timed filter starts and gives you a fright.",
            "mild_failure": "Something brushes your ankle and you finish the swim on the side.",
            "failure": "The lights snap on and you're caught mid-backstroke by the whole cleaning rota.",
            "critical_failure": "The pool cover rolls across with you under it. You're found at dawn, very wrinkled.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "stress": "-L",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-XS",
            },
            "sets": {
                "flags": ["mood_inspired"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_locker_coin",
                                "option": "shout_for_the_caretaker",
                                "outcome": "win",
                            }
                        ]
                    },
                    "failure": "The lights snap on. It's the caretaker from the locker business, and he has brought the whole cleaning rota to see you mid-backstroke.",
                },
            ],
        },
        {
            "label": "Follow the footprints",
            "description": "They're small and very neat.",
            "critical_success": "They lead to a cupboard of lost goggles and a tin of coins with a note that says For Your Trouble.",
            "success": "They lead to an open fire door. Very considerate of somebody.",
            "mild_success": "They go round in a circle twice, then out of the window.",
            "mild_failure": "They stop behind you.",
            "failure": "You follow them into the plant room and the door shuts.",
            "critical_failure": "They turn out to be yours, from tomorrow. You don't sleep.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+L",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_sets": {
                "flags": ["mood_paranoid"],
            },
        },
        {
            "label": "Ring the emergency number",
            "description": "It's on a sticker.",
            "critical_success": "The manager is so relieved you didn't sue that she gives you a year of free swims and a robe.",
            "success": "Someone comes within ten minutes with a key and an apology.",
            "mild_success": "They come eventually. You wait in a towel, reading fire notices.",
            "mild_failure": "The number is a pizza place. They are kind but unhelpful.",
            "failure": "You're stuck till morning on a pile of floats.",
            "critical_failure": "You set off the alarm and the fire brigade meets you in your trunks.",
            "difficulty": "easy",
            "effects": {
                "social": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Croak into the dark",
            "key": "member_croak_hello",
            "description": "Those footprints are very damp.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "It's a young frog of good family who got locked in too. Its grateful parents send a coin from the deep.",
            "success": "A croak comes back, then a frog with a key. It's good to have friends.",
            "mild_success": "Somebody croaks back. You have a pleasant, puzzling chat until dawn.",
            "mild_failure": "The croak that comes back is much deeper than you'd like.",
            "failure": "Nothing croaks back. Something else does a sort of cough.",
            "critical_failure": "You've used the formal greeting, and whatever it is expects a banquet.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
