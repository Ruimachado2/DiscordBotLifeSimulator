# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   camp_stove_comes_home [camping/stove_comes_home.py]: lend on a win (in 3 to 8 days)
# --- End of story links ---

# The Little Blue Stove

EVENT = {
    "id": "camp_little_blue_stove",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Little Blue Stove",
    "description": "You have six sausages, one little blue camping stove and a box of damp matches. The man on the next pitch is eyeing your stove over his cold beans.",
    "options": [
        {
            "label": "Lend him the stove",
            "description": "You can eat after him.",
            "critical_success": "He's so touched he cries into his beans and swears on his mallet to repay you handsomely.",
            "success": "He thanks you warmly, takes the stove next door and promises to see you right.",
            "mild_success": "He takes the stove with a nod. You get it back later, you hope.",
            "mild_failure": "He burns the beans on it and hands them to you as if that's a present.",
            "failure": "He boils it dry, sets fire to a tea towel and blames your stove.",
            "critical_failure": "He melts your stove, your sausages are trodden in the panic, and you pay for his windbreak.",
            "key": "lend",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_stove_comes_home",
                                "option": "accept_the_tea_towel",
                            },
                        ],
                    },
                    "success": "It's him again, with the same cold beans and the same hopeful face. You hand it over, and hope for pie.",
                    "failure": "It's him again. This time he boils it dry and blames your stove, having learnt nothing.",
                },
            ],
        },
        {
            "label": "Cook a feast",
            "description": "Six sausages, done properly.",
            "critical_success": "The smell brings the whole field over. They leave coins in your mug and call you Chef.",
            "success": "Perfect sausages, evenly brown. You will think about them for years.",
            "mild_success": "Black on one side, pink on the other. Average them out.",
            "mild_failure": "The matches fail. You eat a cold sausage and tell yourself it's continental.",
            "failure": "The stove flares and takes your left eyebrow with it.",
            "critical_failure": "The sausages, the stove and the picnic blanket all go up together. The warden charges you for the scorched grass.",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "health": "+XS",
            },
            "failure_effects": {
                "health": -15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {"critical_failure": -90},
            "text_variants": [
                {
                    "conditions": {
                        "experiences": ["master_baker"],
                    },
                    "success": "Sausages, in rolls you made yourself on a camping stove. People walk over from the next county to look.",
                    "failure": "You were so busy on the bread that the stove flared and took your left eyebrow.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "food_wasp_delivery",
                                "option": "ask_for_guard_duty",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A small striped guard takes up position around the pan. Nobody comes near, and you eat six perfect sausages in total peace.",
                    "failure": "The wasp guard arrives to protect your sausages and mistakes you for a threat to them. You eat from a distance, badly.",
                },
            ],
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Walk to the chip van",
            "description": "It's only two fields.",
            "critical_success": "It's your lucky night: you're the thousandth customer and your chips come with a crisp note on top.",
            "success": "Hot chips, plenty of vinegar, a lovely walk back.",
            "mild_success": "They've only got scraps left, but they're good scraps.",
            "mild_failure": "You eat them all before you get back and regret the pace.",
            "failure": "The van has gone. You walk back in the dark with nothing but an appetite.",
            "critical_failure": "A goose takes the chips, the paper and very nearly a finger.",
            "effects": {
                "money": "-XS",
                "happiness": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "critical_failure_effects": {"health": -15},
        },
    ],
}
