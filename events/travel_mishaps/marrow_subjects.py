# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_accidental_parade [travel_mishaps/accidental_parade.py]: wave_like_royalty on a big win (in 6 to 15 days)
# --- End of story links ---

# A Letter From Your Subjects

EVENT = {
    "id": "travel_marrow_subjects",
    "title": "A Letter From Your Subjects",
    "after": {
        "event": "travel_accidental_parade",
        "option": "wave_like_royalty",
        "outcome": "big_win",
        "in_days": [6, 15],
    },
    "once": True,
    "description": "A letter with a marrow on the seal. The city that crowned you Marrow Monarch has an argument: two growers both say they have the largest vegetable, and only their ruler can decide.",
    "options": [
        {
            "label": "Rule by post",
            "description": "Without seeing them, but very sure.",
            "critical_success": "Your ruling is carved over the market door and a tribute arrives in a fat envelope.",
            "success": "Both growers accept and send seeds.",
            "mild_success": "One accepts. One is thinking about it.",
            "mild_failure": "You muddle their names.",
            "failure": "There are riots, of a mild and leafy kind.",
            "critical_failure": "You lose your crown by airmail and pay for the stamp.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Send a marrow in your place",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_marrow_at_home",
                                "option": "stuff_it_and_feed_the_street",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "It runs things beautifully. You're glad you didn't cook this one.",
                    "failure": "It comes back with a note. Word has reached them that you once served a marrow for supper.",
                },
            ],
            "description": "It will stand in for you.",
            "critical_success": "Your stand-in marrow is received with such awe that both growers weep and make it up.",
            "success": "It runs things beautifully.",
            "mild_success": "It arrives a bit damaged and is worshipped anyway.",
            "mild_failure": "It is held up by customs.",
            "failure": "It comes back with a note.",
            "critical_failure": "It is entered in the contest and beats them both. Uproar.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Give up the crown",
            "key": "abdicate",
            "description": "The crown is too heavy for you.",
            "critical_success": "Your farewell letter is so moving that they vow to stay your subjects anyway, and vote you a small pension, paid once.",
            "success": "They accept with a parade, held without you, and name you Retired Monarch.",
            "mild_success": "They accept, keep your sash and go on calling you Your Majesty.",
            "mild_failure": "They refuse to accept.",
            "failure": "Your goodbye letter is read as a declaration of war on courgettes.",
            "critical_failure": "You are crowned again, by post, more firmly.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
