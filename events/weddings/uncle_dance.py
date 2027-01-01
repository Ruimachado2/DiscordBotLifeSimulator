# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wed_uncle_rematch [weddings/uncle_rematch.py]: accept_the_challenge on a win (in 5 to 12 days)
# --- End of story links ---

# Someone's Uncle Wants a Dance-Off

EVENT = {
    "id": "wed_uncle_dance",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Someone's Uncle Wants a Dance-Off",
    "description": "A large uncle in a loosened tie has pointed at you, then at the floor. The DJ has noticed. A circle is forming.",
    "options": [
        {
            "label": "Accept the challenge",
            "description": "Unleash everything.",
            "critical_success": "You do something with your knees that nobody can name. The uncle bows. Clips are everywhere by morning.",
            "success": "You out-dance him cleanly and he shakes your hand.",
            "mild_success": "A draw. You both need a sit down.",
            "mild_failure": "Your best move is his warm-up.",
            "failure": "Your trousers give way mid-spin.",
            "critical_failure": "You kick the DJ's deck across the room and are asked to replace a speaker.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"fitness": "+M", "social": "+M"},
            "failure_effects": {"health": -15, "happiness": "-S"},
            "critical_success_sets": {"flags": ["mood_viral"]},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_uncle_rematch",
                                "option": "dance_it_out_on_the_pavement",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "'Kerb, floor, it makes no difference,' says the uncle sadly, and you "
                    "out-dance him cleanly again.",
                    "failure": "You beat him on the pavement, but this is a proper floor. Your trousers "
                    "give way mid-spin.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_uncle_dance",
                                "option": "accept_the_challenge",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "'I remember you,' says the uncle, and rolls up his sleeves. You out-dance him again.",
                    "failure": "'I remember you,' says the uncle. He has been practising, and your trousers give way mid-spin.",
                },
            ],
        },
        {
            "label": "Invent a new move",
            "description": "Call it something confident.",
            "critical_success": "The whole marquee copies you. It will be done at every wedding in the county.",
            "success": "It catches on for one glorious song.",
            "mild_success": "Two people join in, one of them to help you up.",
            "mild_failure": "It looks a lot like you're searching for a contact lens.",
            "failure": "A first aider arrives, assuming the worst.",
            "critical_failure_effects": {"health": -30},
            "critical_failure": "You put your back out and stay like that for the last dance.",
            "conditions": {"personality": {"outgoing": {"min": 1}}},
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Sway politely",
            "description": "Feet barely moving.",
            "critical_success": "Your sway is so serene that the uncle joins you, weeping gently.",
            "success": "You sway, he tires himself out, honour is satisfied.",
            "mild_success": "You sway for three songs longer than you meant to.",
            "mild_failure": "He picks you up and dances with you anyway.",
            "failure": "He calls your sway 'an insult to the family'.",
            "critical_failure": "You sway backwards into the cake table.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_uncle_rematch",
                                "option": "turn_the_music_down",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "He has not forgotten your chat about volume. He dances quietly, tires "
                    "himself out, and honour is satisfied.",
                    "failure": "He is still sore about the volume, and calls your sway 'an insult to the "
                    "family'.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_uncle_dance",
                                "option": "accept_the_challenge",
                                "outcome": "loss",
                            },
                        ],
                    },
                    "success": "Having tried competing before, you sway. He tires himself out, and honour is satisfied.",
                    "failure": "He remembers when you used to try. He calls your sway 'an insult to the family'.",
                },
            ],
        },
        {
            "label": "Hide in the toilets",
            "description": "A classic.",
            "critical_success": "You find a quiet cubicle, a dropped banknote and twenty minutes of bliss.",
            "success": "By the time you emerge he's challenged a pensioner instead.",
            "mild_success": "You miss the dance-off and also the cake.",
            "mild_failure": "The lock sticks and you miss a fair chunk of the evening.",
            "failure": "He's waiting outside, still dancing.",
            "critical_failure": "You climb out of the window into the pond.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Do the turnip move",
            "description": "Your mum's followers would.",
            "critical_success": "The whole marquee knows it. The uncle learns it on his knees and calls you his teacher.",
            "success": "Eighty guests do the turnip move behind you. The uncle is swept away.",
            "mild_success": "A few guests join in and the uncle looks puzzled enough to stop.",
            "mild_failure": "You trip, and someone shouts about your turnip legs.",
            "failure": "The uncle knows it better than you.",
            "critical_failure": "You kick a table of turnip mash across the bridesmaids.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "family_mum_viral",
                        "option": "join_her_in_the_next_video",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
