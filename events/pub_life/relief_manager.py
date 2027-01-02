# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_behind_the_bar [pub_life/behind_the_bar.py]: pull_pints, offer_crisps_only on a win (in 6 to 16 days)
# May book:
#   pub_pirate_encore [pub_life/pirate_encore.py]: throw_a_themed_night on a big win (in 4 to 10 days)
# --- End of story links ---

# Mine Host

EVENT = {
    "id": "pub_relief_manager",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "In Charge of the Pub",
    "description": "The landlord is going to her sister's wedding and wants someone she can trust to run the pub for a whole weekend. She has looked at everyone else. It's you.",
    "after": [
        {
            "event": "pub_behind_the_bar",
            "option": "pull_pints",
            "outcome": "win",
            "in_days": [
                6,
                16,
            ],
        },
        {
            "event": "pub_behind_the_bar",
            "option": "offer_crisps_only",
            "outcome": "win",
            "in_days": [
                6,
                16,
            ],
        },
    ],
    "options": [
        {
            "label": "Run it by the book",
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
                    "success": "A goose team comes in for a quiz practice and behaves for you, of all people. A smooth weekend and a fair wage.",
                    "failure": "Your old quiz team-mates practise in the cellar, leave the tap on, and you're bailing until Monday.",
                },
            ],
            "description": "Open on time, close on time.",
            "critical_success": "The till is up, the floor is clean and she pays you double with tears in her eyes.",
            "success": "A smooth weekend and a fair wage for it.",
            "mild_success": "Mostly smooth. One barrel got away.",
            "mild_failure": "The till is short and you can't think why.",
            "failure": "The cellar floods and you're bailing until Monday.",
            "critical_failure": "You lock yourself out with the pub full. Guess who pays for the door.",
            "effects": {
                "money": "+M",
                "social": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Throw a themed night",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_ferret_fan",
                                "option": "become_the_ferret_s_manager",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The ferret you manage makes a personal appearance as ship's cat. Everyone drinks up.",
                    "failure": "The ferret you manage was made to walk the plank. It was a bad idea, and its contract says it shouldn't have happened.",
                },
            ],
            "description": "Pirates. Definitely pirates.",
            "critical_success": "The finest night in living memory. She comes home to a full till and a parrot.",
            "success": "Everyone dressed up and drank up.",
            "mild_success": "Three pirates and a man who thought it said pilots.",
            "mild_failure": "Nobody dresses up but you.",
            "failure": "The plank was a bad idea.",
            "critical_failure": "The pirates take the dartboard and you're replacing it.",
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Politely pass",
            "description": "One hour was plenty.",
            "critical_success": "She respects it so much that your next drink is on the house, and the one after.",
            "success": "No hard feelings. You drink there in peace.",
            "mild_success": "She's a bit short with you for a day.",
            "mild_failure": "She asks again, in front of everyone.",
            "failure": "Her nephew runs it and she blames you for the state of it.",
            "critical_failure": "The keys come through your letterbox anyway, and you're running it in your slippers.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
