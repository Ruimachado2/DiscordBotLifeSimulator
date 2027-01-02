# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wx_frog_petition [weather/frog_petition.py]: ask_what_they_want on a win (in 5 to 12 days)
# --- End of story links ---

# A Light Shower of Frogs

EVENT = {
    "id": "wx_frog_shower",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Light Shower of Frogs",
    "description": "The forecast said a light shower. It did not say of what. Small, damp frogs with strong political views are landing softly all over the pavement.",
    "options": [
        {
            "label": "Catch them in a tea towel",
            "description": "A soft landing for all.",
            "critical_success": "You save hundreds. A group of them returns that evening to make you a Friend of the Pond, with a ribbon.",
            "success": "You catch plenty and set them down by the canal. They're grateful.",
            "mild_success": "You catch a few and drop a few, apologising.",
            "mild_failure": "One of them really does not like the tea towel.",
            "failure": "You miss every one, and they have long memories.",
            "critical_failure": "You flick one into a passing gentleman's hat. It was their leader.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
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
            "critical_success_sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_frog_petition",
                                "option": "carry_them_there_in_a_washing_up_bowl",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Some of them remember the washing-up bowl and hop in politely. You set them "
                    "down by the canal.",
                }
            ],
        },
        {
            "label": "Put up an umbrella",
            "description": "Sensible.",
            "critical_success": "They bounce merrily off and form a queue to have another go. A crowd pays to watch.",
            "success": "You stay dry and frog-free.",
            "mild_success": "Only one gets down your neck.",
            "mild_failure": "They ride on top, chanting.",
            "failure": "The umbrella falls apart under the weight of their arguing.",
            "critical_failure": "Your umbrella catapults a frog through a shop window. You're the one holding it.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Ask what they want",
            "description": "They seem to have a point.",
            "critical_success": "You help them write their list of demands. It's the finest thing you've ever written.",
            "success": "You learn a great deal about drainage.",
            "mild_success": "They want something about lily pads. You nod.",
            "mild_failure": "They want you to sign a petition with a very wet pen.",
            "failure": "You're stuck between two groups of frogs.",
            "critical_failure": "You say 'toad' by mistake.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
            "critical_failure_sets": {
                "rep": {
                    "frogs": "-2",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_frog_petition",
                                "option": "speak_for_them",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "They want the other half of the second ditch. You learn a great deal about "
                    "drainage.",
                    "failure": "Half of them love the ditch you won and half want a better one. You're stuck between two groups of frogs.",
                }
            ],
        },
        {
            "label": "Greet them as a Friend of the Pond",
            "description": "Wear the ribbon.",
            "critical_success": "They carry you round the block and leave a coin from every wishing pond in the county.",
            "success": "They recognise the ribbon, bow and hop off in an orderly fashion.",
            "mild_success": "Most of them recognise it.",
            "mild_failure": "The ribbon is upside down, which means something else.",
            "failure": "They have a new leader, who doesn't recognise your ribbon.",
            "critical_failure": "You've worn it to a rival pond's demonstration.",
            "conditions": {
                "happened": [
                    {
                        "event": "wx_frog_shower",
                        "option": "catch_them_in_a_tea_towel",
                        "outcome": "critical_success",
                    }
                ]
            },
            "effects": {"social": "+M", "happiness": "+M"},
            "difficulty": "easy",
            "sets": {"rep": {"frogs": "+1"}},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Receive them as Ambassador",
            "key": "member_official_welcome",
            "description": "Sash on, straight face.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "You welcome them so grandly that they vote on the pavement to think the world of you.",
            "success": "A short speech, a few directions to the canal, and every frog knows where it is.",
            "mild_success": "They queue up, more or less, and you stamp a few of their feet with a potato stamp.",
            "mild_failure": "Every one of them wants a private audience.",
            "failure": "They're from a pond that yours has never accepted, and they think your sash is an insult.",
            "critical_failure": "You welcome them in the wrong frog accent. You've just announced something, and nobody is sure what.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"frogs": "+1"}},
        },
    ],
}
