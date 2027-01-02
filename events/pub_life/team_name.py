# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_rival_table [pub_life/rival_table.py]: a_dreadful_pun on a big win (in 2 days)
# --- End of story links ---

# Name That Team

EVENT = {
    "id": "pub_team_name",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Name That Team",
    "description": "You've been pulled into a quiz team at the Drowned Ferret. The sheet needs a team name, and the last one was thrown out for being too rude.",
    "options": [
        {
            "label": "A dreadful pun",
            "description": "Quizteama Aguilera and friends.",
            "critical_success": "The whole pub groans, then applauds. You win the round, the quiz and a free packet of crisps.",
            "success": "The pun lands and your team wins by a point.",
            "mild_success": "A mild groan and a respectable third place.",
            "mild_failure": "Three other teams have the same pun.",
            "failure": "The quizmaster refuses to read it out and docks a point.",
            "critical_failure": "The pun is about the quizmaster's wife. You come last, forcibly.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Something intimidating",
            "description": "The Brain Reapers.",
            "critical_success": "Rivals weep before question one. You win by a mile and can't stop mentioning it.",
            "success": "A fearsome name and a strong finish.",
            "mild_success": "You frighten one team of pensioners, who beat you anyway, narrowly.",
            "mild_failure": "Nobody is frightened. A man laughs into his beer.",
            "failure": "You score two, both on the picture round.",
            "critical_failure": "You score nothing. The Brain Reapers are still discussed at the bar.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "critical_success_sets": {"flags": ["mood_insufferable"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_beaks_at_the_reception",
                                "option": "charge_with_a_tablecloth",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The Tablecloth Chargers. Word of the wedding has got about, and you finish strong.",
                },
            ],
        },
        {
            "label": "Just your own names",
            "description": "No fuss.",
            "critical_success": "Honest and humble, you sweep every round and the pot is yours.",
            "success": "A tidy, pleasant evening and a decent score.",
            "mild_success": "Mid-table, and one of your names was spelt wrong.",
            "mild_failure": "The quizmaster reads your full names slowly and people snigger.",
            "failure": "Someone you owe money hears your name and follows you to the bar.",
            "critical_failure": "Your names go up on the wall of shame for confidently answering 'Belgium' to everything.",
            "difficulty": "easy",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "The Top Table Nine",
            "description": "In honour of certain wedding guests.",
            "critical_success": "A goose at the window hears the name, comes in and answers the whole geography round for you.",
            "success": "The name earns respect, and so does your score.",
            "mild_success": "A decent score and a nod from the doorway.",
            "mild_failure": "The quizmaster doesn't get it and won't let it go.",
            "failure": "A goose at the window hears your answers and leaves in disgust.",
            "critical_failure": "Nine geese arrive to ask who said you could.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {
                "critical_failure": {"geese": "-1"},
                "failure": {"geese": "-1"},
                "critical_success": {"geese": "+1"},
            },
            "conditions": {
                "happened": [
                    {
                        "event": "wed_beaks_at_the_reception",
                        "option": "lay_them_extra_places",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
