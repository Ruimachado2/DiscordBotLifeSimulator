# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_oak_ruling [the_park/oak_ruling.py]: join_the_gossip on a win (in 5 to 12 days)
# --- End of story links ---

# The Dog Walkers' Circle

EVENT = {
    "id": "park_dog_walker_circle",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Dog Walkers' Circle",
    "description": "The dog walkers meet by the big oak every day and discuss things in low voices. You don't have to have a dog to be curious. Today they've beckoned you over.",
    "options": [
        {
            "label": "Join the gossip",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_jogger_overtake",
                                "option": "cut_across_the_grass",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "failure": "The jogger got here first. Everyone has heard about you and the short cut.",
                },
            ],
            "description": "Just listen. And add a bit.",
            "critical_success": "You know something nobody else does. They give you the good spot by the trunk and the freedom of the oak.",
            "success": "You swap some fine gossip and leave glowing.",
            "mild_success": "You learn who's been putting grass cuttings in whose bin. It's something.",
            "mild_failure": "You tell a story about someone who turns out to be in the circle.",
            "failure": "They fall silent every time you speak.",
            "critical_failure": "Your gossip reaches the whole town by teatime, with your name on it.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Bring your own pet",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_best_in_show",
                                "option": "train_hard_for_weeks",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word of the village show has got round. You and {pet} are mobbed.",
                },
            ],
            "description": "A ticket in.",
            "critical_success": "Your pet is elected chair. You're allowed to hold the lead and take notes.",
            "success": "{pet} makes friends, and so do you, because you came together.",
            "mild_success": "{pet} is accepted on probation.",
            "mild_failure": "{pet} refuses to acknowledge any of the dogs.",
            "failure": "{pet} eats a member's glove.",
            "critical_failure": "{pet} starts a fight that takes four leads and a park keeper to untangle.",
            "conditions": {"pets": {"min": 1}},
            "checks": {"happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Wave and keep walking",
            "description": "You know too little to be safe.",
            "critical_success": "Your mysterious wave becomes the talk of the circle. They now think you're somebody.",
            "success": "You escape with your secrets intact.",
            "mild_success": "You escape, but one of the spaniels comes with you for a while.",
            "mild_failure": "You walk off the wrong way and have to pass them again. Twice.",
            "failure": "They think you're ignoring them on purpose.",
            "critical_failure": "You trip over a lead stretched across the path and join the circle lying down.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
