# The Microphone Chooses You

EVENT = {
    "id": "pub_microphone",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Microphone Chooses You",
    "description": "It's karaoke night. The machine, which has been behaving strangely, has put your name on the screen. You didn't give it your name.",
    "options": [
        {
            "label": "Belt out a power ballad",
            "description": "Key change and all.",
            "critical_success": "You hold the last note so long the windows hum. A talent scout for a garden centre weeps.",
            "success": "The pub joins in on the chorus, arms aloft.",
            "mild_success": "You make the high note on the second attempt.",
            "mild_failure": "Your voice cracks in a place where there wasn't even singing.",
            "failure": "The pub empties into the beer garden, in the rain.",
            "critical_failure": "Every glass on the shelf gives up. The landlord sends you the damage.",
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": -130},
            "critical_success_sets": {"flags": ["mood_viral"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_microphone",
                                "option": "belt_out_a_power_ballad",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The pub has been waiting for this. They join in from the first line, arms aloft.",
                    "failure": "The pub was expecting what you did last time. It empties into the beer garden, in the rain.",
                },
            ],
        },
        {
            "label": "Mumble through a classic",
            "description": "Eyes on the floor.",
            "critical_success": "Your mumble is found deeply moving. Someone buys you a drink and cries into theirs.",
            "success": "Perfectly decent. Warm applause.",
            "mild_success": "You get the words right for the verses people know.",
            "mild_failure": "You sing the instructions on the screen as well as the lyrics.",
            "failure": "You're a whole song behind.",
            "critical_failure": "You drop the microphone in a pint and get a shock for it.",
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-XS"},
            "failure_effects": {"health": "-XS"},
            "critical_failure_sets": {"flags": ["mood_electrified"]},
        },
        {
            "label": "Argue with the machine",
            "description": "Who told you?",
            "critical_success": "The screen apologises and plays your favourite song as a peace offering.",
            "success": "It backs down and calls someone else.",
            "mild_success": "It backs down, but saves your name for later.",
            "mild_failure": "It displays your argument as lyrics and the pub sings along.",
            "failure": "It plays the same song at you until you leave.",
            "critical_failure": "It reads out your search history in a lovely baritone.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"appliances": "+1"}},
            "failure_sets": {"rep": {"appliances": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "pet_toaster",
                        ],
                    },
                    "success": "You mention who you live with. It has heard of your toaster, and calls someone else.",
                },
                {
                    "conditions": {
                        "flags": [
                            "toaster_grudge",
                        ],
                    },
                    "failure": "It has been talking to a toaster you know. It plays the same song at you until you leave.",
                },
            ],
            "critical_failure_effects": {"social": -25, "happiness": -15},
        },
    ],
}
