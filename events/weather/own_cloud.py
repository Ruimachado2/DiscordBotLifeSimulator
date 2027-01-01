# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wx_cloud_trick [weather/cloud_trick.py]: befriend on a win (in 2 days)
# --- End of story links ---

# A Cloud All to Yourself

EVENT = {
    "id": "wx_own_cloud",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Cloud All to Yourself",
    "description": "A small grey cloud, about the size of a sofa cushion, has taken up position two feet above your head. It is raining, but only on you.\n\nWhen you move, it moves. When you stop, it looks expectant.",
    "options": [
        {
            "label": "Make friends with it",
            "description": "Introduce yourself.",
            "critical_success": "The cloud is overjoyed. It stops raining on you and offers gentle shade whenever required.",
            "success": "You chat. It eases to a light mist and follows you home like a good sort.",
            "mild_success": "It likes you, and shows this by raining more warmly.",
            "mild_failure": "It can't tell friendliness from an invitation to thunder.",
            "failure": "It takes offence at your tone and drenches you to the vest.",
            "critical_failure": "It weeps with loneliness for a whole day, directly into your shoes.",
            "key": "befriend",
            "checks": {
                "social": 1,
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "health": -15,
                "happiness": "-S",
            },
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_ministry_cloud",
                                "option": "throw_it_a_party",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It has heard about your parties. You chat, it eases to a light mist and "
                    "follows you home like a good sort.",
                    "failure": "It has heard about your parties and was not asked. It takes offence and "
                    "drenches you to the vest.",
                }
            ],
        },
        {
            "label": "Outrun it",
            "description": "It can't be that quick.",
            "critical_success": "You lose it in a multi-storey car park and set three personal bests doing so.",
            "success": "A splendid sprint. The cloud gives up, puffing.",
            "mild_success": "You shake it off eventually, damp on both counts.",
            "mild_failure": "It takes the short cut.",
            "failure": "You slip in your own private puddle.",
            "critical_failure": "You run into a lamp post, and the cloud rains on you while you lie there.",
            "critical_failure_effects": {"health": -30},
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+L",
            },
            "failure_effects": {
                "health": -20,
            },
        },
        {
            "label": "Carry on under an umbrella",
            "description": "Refuse to acknowledge it.",
            "critical_success": "Your calm is so complete that gardeners pay good money to stand you over their lettuces.",
            "success": "You stay dry and unbothered until it wanders off.",
            "mild_success": "Your top half stays dry.",
            "mild_failure": "It rains sideways.",
            "failure": "Your umbrella gives out, noisily.",
            "critical_failure": "It summons a gust that takes the umbrella into a stranger's conservatory, through the glass.",
            "difficulty": "easy",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-XS",
                "critical_failure": "-M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_haunted_umbrella",
                                "option": "apologise_to_the_umbrella",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The umbrella, having had its apology, takes your side. You stay dry and unbothered until the cloud wanders off.",
                    "failure": "The umbrella remembers it has feelings and refuses to open in front of strangers.",
                },
            ],
        },
    ],
}
