# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   shroom_custard_ferry [mushrooms/custard_ferry.py]: ask_him_how_he_is on a win (in 8 to 16 days)
# --- End of story links ---

# Mr Teaspoon gives the long answer.

EVENT = {
    "id": "home_teaspoon_letter",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Letter Smelling of Custard",
    "after": {
        "event": "shroom_custard_ferry",
        "option": "ask_him_how_he_is",
        "outcome": "win",
        "in_days": [8, 16],
    },
    "description": "A yellow, sticky envelope is on the mat. 'Dear passenger,' it says, in a round hand. 'You asked how I was. I have been thinking about it ever since. Would you like the long answer?' There is a teaspoon stamped on the back.",
    "options": [
        {
            "label": "Read all nine pages",
            "description": "He's waited thirty years.",
            "critical_success": "By page nine you know everything about his knees, and he encloses a golden sugar lump that fetches a fortune.",
            "success": "It's a lovely long letter. You feel you've done some good.",
            "mild_success": "You skim the part about the oars.",
            "mild_failure": "The pages are stuck together with custard.",
            "failure": "Page six asks what you meant by your tone.",
            "critical_failure": "You nod off and dream you're rowing. You wake with blisters.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Write back and ask more",
            "description": "How's the river?",
            "critical_success": "He's so happy that your kitchen smells of pudding and happiness for a week.",
            "success": "A warm correspondence begins and ends, both at the right moment.",
            "mild_success": "His reply is mostly about lumps.",
            "mild_failure": "You don't know where to post it.",
            "failure": "He thinks your question about lumps was an insult.",
            "critical_failure": "He comes round. In person. Through the letterbox, folded over.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
        },
        {
            "label": "Put it in the cutlery drawer",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_teaspoon_man",
                                "option": "open_the_cutlery_drawer",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The drawer has had a small visitor before and knows what to do. It makes the letter very welcome.",
                    "mild_success": "You feel a bit mean. The drawer, used to visitors by now, makes room anyway.",
                },
            ],
            "description": "With its own kind.",
            "critical_success": "In the morning every spoon you own is polished to a mirror.",
            "success": "The drawer seems pleased.",
            "mild_success": "You feel a bit mean.",
            "mild_failure": "The drawer smells of custard for good.",
            "failure": "The other spoons won't stop talking about it.",
            "critical_failure": "Every spoon you own goes on strike.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
