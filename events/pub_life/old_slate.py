# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_slate_photograph [pub_life/slate_photograph.py]: ask_who_you_were_with on a win (in 3 to 10 days)
# --- End of story links ---

# The Slate from 1994

EVENT = {
    "id": "pub_old_slate",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Slate from 1994",
    "description": "Wiping the board where she writes what people owe, the landlord finds your name above a long list of port and lemon drinks from 1994. She looks at you, and waits.",
    "options": [
        {
            "label": "Deny everything",
            "conduct": "shifty",
            "description": "You were never here.",
            "critical_success": "You argue so well she rubs it out and apologises with a drink.",
            "success": "She squints, shrugs and wipes it off.",
            "mild_success": "She wipes off most of it.",
            "mild_failure": "She doesn't believe you, but lets you work it off washing glasses.",
            "failure": "A photograph on the wall shows you with a port and lemon. You pay.",
            "critical_failure": "Every regular remembers you vividly. You pay with interest.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": -180},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_old_slate",
                                "option": "work_it_off",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You point out that you scrubbed this off once already. She squints, shrugs and wipes it again.",
                    "failure": "You say you've already paid. She produces the photograph. You pay again.",
                },
            ],
        },
        {
            "label": "Work it off",
            "description": "A bucket and a cloth.",
            "critical_success": "You scrub so well that she finds she owed you, and counts it out.",
            "success": "An evening of honest hard work pays it off.",
            "mild_success": "You clear most of it and break only one glass.",
            "mild_failure": "You're still mopping at midnight.",
            "failure": "You break a shelf of glasses and what you owe doubles.",
            "critical_failure": "You wash the whole board, and every debt in town is gone. There is uproar.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_behind_the_bar",
                                "option": "pull_pints",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "She's seen you behind her bar. One evening pulling pints and it's gone.",
                },
            ],
        },
        {
            "label": "Ask who you were with",
            "description": "Curiosity.",
            "critical_success": "An old photo surfaces and the whole pub has a marvellous night guessing.",
            "success": "She tells a long, warm story that can't possibly be about you. You enjoy it.",
            "mild_success": "She starts the story, then has to change a barrel.",
            "mild_failure": "'You know who,' she says. You don't.",
            "failure": "Several regulars go pale and move away from you.",
            "critical_failure": "The lights go out, and when they come back there's a fresh port and lemon in front of you.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
    ],
}
