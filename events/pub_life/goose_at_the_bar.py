# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_goose_quiz [pub_life/goose_quiz.py]: serve_it_politely on a win (in 4 to 12 days)
# --- End of story links ---

# A Goose Orders a Half

EVENT = {
    "id": "pub_goose_at_the_bar",
    "faction": "geese",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Goose Orders a Half",
    "description": "A goose is standing at the bar, waiting to be served. The landlord is pretending to be busy and pushes the job your way.",
    "options": [
        {
            "label": "Serve it politely",
            "description": "A half of mild beer, in a clean glass.",
            "critical_success": "It leaves a tip in very old coins, and no goose ever hisses at your table again.",
            "success": "It drinks, nods and leaves a coin.",
            "mild_success": "It sends back the glass, then accepts the second.",
            "mild_failure": "It wanted a slice of lemon. It will remember this.",
            "failure": "It sits there glaring until you fetch eleven more for its friends.",
            "critical_failure": "You ask it for identification. The silence is awful.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_beaks_at_the_reception",
                                "option": "lay_them_extra_places",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "It has clearly heard about the wedding. It drinks, nods and leaves a coin.",
                    "failure": "It has heard about the wedding, and expects the same hospitality for eleven friends.",
                },
            ],
        },
        {
            "label": "Ask it to settle up first",
            "description": "No tabs for birds.",
            "critical_success": "It buys the whole pub a round. The landlord nearly faints.",
            "success": "It settles in full and respects you for asking.",
            "mild_success": "It settles half of its half.",
            "mild_failure": "It settles up with a button.",
            "failure": "It leaves without paying, and you're made to cover it.",
            "critical_failure": "It takes the till drawer on the way out.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "money_lost": {"failure": "-XS", "critical_failure": -120},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "goose_lodger",
                        ],
                    },
                    "failure": "It says your lodger will vouch for it, and walks out. You're made to cover it.",
                    "mild_failure": "It settles up with a button it says it got from your lodger.",
                },
            ],
        },
        {
            "label": "Challenge it at darts",
            "description": "Loser buys.",
            "critical_success": "You beat it fairly. It's the first time on record, and you're unbearable about it.",
            "success": "You win and it buys you a drink with great ceremony.",
            "mild_success": "A draw. It insists on a replay you can't avoid.",
            "mild_failure": "It wins, holding the dart in its beak.",
            "failure": "It wins with three bullseyes and doesn't even look.",
            "critical_failure": "You throw badly and hit nothing but its hat. It didn't have a hat before.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "critical_success_sets": {"flags": ["mood_insufferable"]},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
    ],
}
