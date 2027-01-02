# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_welly_in_oak [village_fete/welly_in_oak.py]: ask_a_goose on a win (in 3 to 9 days)
# --- End of story links ---

# Follows asking a goose to fetch the welly.

EVENT = {
    "id": "fete_welly_goose_favour",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult"],
    "after": {
        "event": "fete_welly_in_oak",
        "option": "ask_a_goose",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "title": "About That Welly",
    "description": "A goose is waiting by your gate. It looks at your shoes, then at the sky, then at you. It fetched a welly for you once, and it seems to think it's your turn.",
    "options": [
        {
            "label": "Do the goose's favour",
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
                    "success": "It knows you joined a goose quiz team, and expects good work. You fish its hat out of a drain. Now you're even.",
                    "failure": "It expected better from someone on a goose quiz team. The favour is looking after an egg, and the egg does not like you.",
                },
            ],
            "description": "Whatever it is.",
            "critical_success": "It only wanted a gate held open. Forty geese file through and each one nods. You'll be remembered.",
            "success": "You fish its hat out of a drain. Now you're even.",
            "mild_success": "You get most of the hat.",
            "mild_failure": "It wants a ladder. You haven't got a long enough one, and it waits while you look.",
            "failure": "The favour is looking after an egg. The egg does not like you.",
            "critical_failure": "You get the whole thing wrong and tidy away something important. There is honking until dark.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Offer bread instead",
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
                    "success": "It takes the bread, mentions your general knowledge to nobody in particular, and says you're even now.",
                    "failure": "Team-mates don't pay in bread. It sends the loaf back with a beak hole through it.",
                },
            ],
            "description": "Surely that covers it.",
            "critical_success": "It weighs the loaf, approves and leaves an old silver button by your door.",
            "success": "It takes the bread and says you're even now.",
            "mild_success": "It takes the bread and will be back about the rest.",
            "mild_failure": "Brown bread. It thought you were a white bread person.",
            "failure": "It sends the loaf back with a beak hole through it.",
            "critical_failure": "Word gets out that you pay in bread. There's a queue.",
            "effects": {"stress": "-S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you never asked it to fetch anything",
            "description": "You did. There were witnesses.",
            "critical_success": "It likes your boldness so much that it forgets the whole thing.",
            "success": "It considers this and, unbelievably, leaves.",
            "mild_success": "It leaves, taking a garden glove as an extra payment.",
            "mild_failure": "It shows you the insole from the welly.",
            "failure": "It sits on your step all afternoon and hisses at visitors.",
            "critical_failure": "It goes to fetch the other thirty-nine.",
            "effects": {"happiness": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
    ],
}
