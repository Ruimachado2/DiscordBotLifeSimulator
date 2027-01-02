# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mutation_gary_wants_a_holiday [mutations/gary_wants_a_holiday.py]: cancel_it_and_argue on high failure (in 1 to 4 days)
# --- End of story links ---

# Gary's New Friends

EVENT = {
    "id": "mutation_gary_new_friends",
    "title": "Gary's New Friends",
    "description": "Since the row about the holiday, your second head has only been talking to strangers. Tonight a whole group of them has turned up for Gary. They've brought crisps.",
    "after": {
        "event": "mutation_gary_wants_a_holiday",
        "option": "cancel_it_and_argue",
        "outcome": "failure",
        "in_days": [
            1,
            4,
        ],
    },
    "once": True,
    "conditions": {
        "flags": ["mut_second_head"],
    },
    "options": [
        {
            "label": "Apologise to Gary",
            "description": "In front of everyone.",
            "critical_success": "Your sorry is so good that the strangers clap and all put money in for the holiday after all.",
            "success": "Gary forgives you. His friends stay for a lovely evening.",
            "mild_success": "Gary accepts, on condition of a day out.",
            "mild_failure": "Gary says he'll think about it, loudly, to someone else.",
            "failure": "Gary reads out a list of your faults. It's alphabetical.",
            "critical_failure": "The strangers take his side and stay until Sunday.",
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Make friends with them too",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_goose_quiz",
                                "option": "join_the_goose_team",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You tell them about your night on a goose quiz team. You and Gary share the same new friends.",
                    "failure": "You tell the one about the goose quiz and Gary corrects every part of it.",
                },
            ],
            "description": "Two can play.",
            "critical_success": "By midnight they like you better. Gary is furious and very impressed.",
            "success": "A good night. You and Gary share the same new friends.",
            "mild_success": "They're polite to you, in the way people are to a friend's neck.",
            "mild_failure": "They keep asking you to move so they can hear Gary.",
            "failure": "You tell a story and Gary corrects every part of it.",
            "critical_failure": "Somebody asks Gary who his friend is.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Put a tea towel over him",
            "description": "Like covering a pet bird's cage.",
            "critical_success": "He falls fast asleep and wakes so refreshed that he's forgotten the whole quarrel.",
            "success": "Silence. The guests take the hint.",
            "mild_success": "He keeps talking, but muffled.",
            "mild_failure": "His friends take the tea towel off and give you a look.",
            "failure": "He bites the tea towel.",
            "critical_failure": "He bites you.",
            "difficulty": "hard",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "health": -15,
            },
        },
    ],
}
