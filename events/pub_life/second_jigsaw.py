# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_lock_in [pub_life/lock_in.py]: do_the_jigsaw on a win (in 5 to 14 days)
# --- End of story links ---

# The Bigger Box

EVENT = {
    "id": "pub_second_jigsaw",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Bigger Box",
    "description": "The landlord has not forgotten who finished her jigsaw. There is a new one on the table, four thousand pieces, all sky. She's already reaching for the bolt.",
    "after": {
        "event": "pub_lock_in",
        "option": "do_the_jigsaw",
        "outcome": "win",
        "in_days": [
            5,
            14,
        ],
    },
    "options": [
        {
            "label": "Roll up your sleeves",
            "description": "Edges first.",
            "critical_success": "You finish before closing. She is so moved that she takes a week off what you owe the pub and adds a tenner.",
            "success": "Done by two. The sky has never looked so complete.",
            "mild_success": "You get the edges done and she lets you go.",
            "mild_failure": "Every piece is the same blue.",
            "failure": "You've been sitting on forty of them.",
            "critical_failure": "The finished corner slides into the fire.",
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Organise the regulars",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_chair_dries_out",
                                "option": "join_the_committee",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You run it like a committee, with written notes. With so many helpers, the sky gets done.",
                    "failure": "You ask who can't come, and they all say they can't and go home.",
                },
            ],
            "description": "A rota, a tea urn, a plan.",
            "critical_success": "A production line of pensioners finishes it in an hour. You are made chair of jigsaws.",
            "success": "With so many helpers, the sky gets done.",
            "mild_success": "It gets done, mostly, with some forcing.",
            "mild_failure": "Two regulars fight over a cloud.",
            "failure": "They all go home and leave you with it.",
            "critical_failure": "Someone's dog eats the middle.",
            "effects": {
                "social": "+L",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Run before the bolt goes",
            "description": "Know the warning signs.",
            "critical_success": "You're out with a second to spare, and find a note on the path.",
            "success": "A clean escape. She waves the box lid at you through the window.",
            "mild_success": "You escape without your coat.",
            "mild_failure": "The bolt goes just as you touch the door.",
            "failure": "You run into the cupboard. She bolts that too.",
            "critical_failure": "You go through the window, and the cost is added to what you owe.",
            "effects": {
                "stress": "-S",
                "fitness": "+XS",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Call in your subjects",
            "description": "A monarch has people. Small ones.",
            "critical_success": "Eight hundred spiders finish the sky before the kettle boils. The landlord weeps and clears what you owe.",
            "success": "Your subjects pass the pieces along. It's done by ten.",
            "mild_success": "They do the edges and want a break.",
            "mild_failure": "They web the pieces to the ceiling.",
            "failure": "They rule that sky is not their department.",
            "critical_failure": "They web the landlord to her own chair and you're to blame.",
            "conditions": {
                "flags": ["spider_powers"],
                "happened": [
                    {"event": "spider_matters_of_state", "option": "rule_wisely", "outcome": "win"}
                ],
            },
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
