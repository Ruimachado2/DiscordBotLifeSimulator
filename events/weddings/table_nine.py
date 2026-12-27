# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wed_table_nine_marrow [weddings/table_nine_marrow.py]: put_them_side_by_side on a big win (in 6 to 14 days)
# --- End of story links ---

# Table Nine

EVENT = {
    "id": "wed_table_nine",
    "stages": ["adult", "senior"],
    "title": "Table Nine",
    "description": "The couple have given up on the seating plan and handed it to you. Table nine currently holds two people who have not spoken since the marrow show.",
    "options": [
        {
            "label": "Put them side by side",
            "description": "Force a peace.",
            "critical_success": "By pudding they're planning a joint allotment. You are hailed as a diplomat.",
            "success": "They talk, grudgingly, then warmly. Nobody throws anything.",
            "mild_success": "They pass the salt to each other without looking. Progress.",
            "mild_failure": "They conduct the whole meal through you.",
            "failure": "A bread roll is thrown. Then the basket.",
            "critical_failure": "Table nine declares war on table ten. You are on table ten.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_table_nine_marrow",
                                "option": "declare_it_a_joint_entry",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "You tell them about the joint marrow. They talk, grudgingly, then warmly. "
                    "Nobody throws anything.",
                    "failure": "You tell them about the joint marrow. These two can't abide marrows. A "
                    "bread roll is thrown, then the basket.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "twilight_marrow_show",
                                "option": "enter_your_marrow",
                            },
                        ],
                    },
                    "success": "You've grown a marrow yourself, and steer them onto compost. They talk, grudgingly, then warmly.",
                    "failure": "One of them brings up your own marrow. A bread roll is thrown, then the basket.",
                },
            ],
        },
        {
            "label": "Build a flowchart",
            "description": "Every grudge, colour coded.",
            "critical_success": "Your chart is flawless. The registrar asks for a copy for the town.",
            "success": "Everyone sits next to someone they can bear.",
            "mild_success": "Only one feud slips through, over by the fire exit.",
            "mild_failure": "The chart is so large it becomes a tablecloth.",
            "failure": "You mix up two colours and seat every ex together.",
            "critical_failure": "The chart gets out. Everyone now knows who can't stand them.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Let them sit where they like",
            "description": "Chaos is also a plan.",
            "critical_success": "They sort themselves out perfectly, and you get the seat by the buffet.",
            "success": "It all works out. You pretend that was the idea.",
            "mild_success": "Mostly fine, apart from a small scrum at the top table.",
            "mild_failure": "You end up on the children's table with a paper crown.",
            "failure": "There are not enough chairs and you are the spare.",
            "critical_failure": "A granny claims your chair, your dinner and your coat.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Sit {hench} between them",
            "description": "A buffer, on wages.",
            "critical_success": "{hench} absorbs every insult with a smile and they run out by pudding. Much more loyal, oddly.",
            "success": "A perfect human buffer. {hench} enjoys the responsibility. More loyal.",
            "mild_success": "{hench} takes most of it, and gets two dinners. More loyal.",
            "mild_failure": "{hench} is hit by a bread roll meant for someone else. Less loyal.",
            "failure": "Both of them turn on {hench}, who looks at you across the marquee. Less loyal.",
            "critical_failure": "{hench} leaves under the table and takes the tablecloth. Less loyal.",
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "sets": {
                "flags": [
                    "hench_loyalty_up",
                ],
            },
            "failure_sets": {
                "flags": [
                    "hench_loyalty_down",
                ],
            },
            "checks": {
                "social": 1,
            },
            "conditions": {
                "flags": [
                    "has_henchperson",
                ],
            },
        },
    ],
}
