# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   swim_goose_rematch [swimming_baths/goose_lane_four.py]: race_it on mild success (in 2 to 8 days)
# --- End of story links ---

# Lane Four Is Taken

EVENT = {
    "id": "swim_goose_in_the_pool",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Lane Four Is Taken",
    "description": "A goose is doing lengths in lane four. It has a swim cap, a proper stroke and a family ticket clipped to the lane rope.",
    "options": [
        {
            "label": "Race it",
            "description": "Lane three, on your marks.",
            "critical_success": "You only just win, by the length of a neck, and a goose's neck is long. The goose bows and lends you its cap for luck.",
            "success": "You win. It accepts the result like a gentleman and honks twice.",
            "mild_success": "You finish at exactly the same time. It demands another race and you pretend not to understand.",
            "mild_failure": "It beats you easily and does an extra length to make a point.",
            "failure": "It beats you, then tells the other geese.",
            "critical_failure": "You splash it by accident. Forty geese arrive at the changing rooms.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "critical_failure_sets": {
                "flags": ["mood_paranoid"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_goose_rematch",
                                "option": "race_it_properly_this_time",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The old rematch is long over, and now it races you just for fun. You win, and it honks twice.",
                    "failure": "It has been training since the rematch. It beats you, then tells the other geese.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_galas_length",
                                "option": "swim_all_forty",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your sponsored-swim legs carry you home first. It accepts the result like a gentleman and honks twice.",
                    "mild_failure": "Not even your sponsored lengths prepared you for this. It does an extra one to make a point.",
                },
            ],
        },
        {
            "label": "Share the lane politely",
            "description": "Keep left.",
            "critical_success": "You swim in such harmony that it names you its pool companion and you get its members' discount for good.",
            "success": "A peaceful swim. You nod to each other at every turn.",
            "mild_success": "Fine, apart from one disagreement about overtaking.",
            "mild_failure": "It takes the middle and you scrape along the rope.",
            "failure": "It bites your toe for drifting.",
            "critical_failure": "You're reported to the management for poor lane etiquette, by the goose, in writing.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-XS",
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_goose_rematch",
                                "option": "concede_with_a_speech",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word of your speech has got about. The goose keeps well to its side and nods at every turn.",
                    "mild_success": "Fine, except that the goose seems to expect another speech.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_goose_caller",
                                "option": "offer_it_a_song",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You hum the tune you once sang down the phone at Puddle FM. A goose who has heard about it nods at every turn.",
                    "failure": "You hum your old phone-in song to be friendly. Word had reached this goose that it was mockery. It bites your toe.",
                },
            ],
        },
        {
            "label": "Complain at the desk",
            "description": "Surely there's a rule.",
            "critical_success": "The rule turns out to favour you. You're given a free swim and the goose a stern leaflet.",
            "success": "They move it to lane six, with apologies all round.",
            "mild_success": "They say they'll have a word, and have a very quiet one.",
            "mild_failure": "The woman at the desk is married to a goose's solicitor, apparently.",
            "failure": "You're told the goose has a membership and you only have a day pass.",
            "critical_failure": "The goose overhears. It remembers faces.",
            "difficulty": "easy",
            "effects": {
                "social": "+XS",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
