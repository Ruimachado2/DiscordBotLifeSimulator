# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_sign_commission [pub_life/sign_commission.py]: a_heroic_ferret on a win (in 5 to 14 days)
# --- End of story links ---

# A New Sign for the Ferret

EVENT = {
    "id": "pub_new_sign",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A New Sign for the Ferret",
    "description": "The pub sign has finally fallen off. The landlord wants a new one painted, and has heard you 'do a bit of art'.",
    "options": [
        {
            "label": "A heroic ferret",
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
                    "success": "Your own client sits for the portrait. A fine ferret, and the landlord pays up gladly.",
                    "failure": "Your client refuses to sit still, so you paint from memory. It looks exactly like the landlord. She's noticed.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_ferret_fan",
                                "option": "join_the_fan_club",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The fan club approves every whisker. A fine ferret, and the landlord pays up gladly.",
                    "failure": "The fan club has notes. So does the landlord, because it looks exactly like her.",
                },
            ],
            "description": "Noble, in a ruff.",
            "critical_success": "It's magnificent. People travel to see it, and the landlord pays well over the odds.",
            "success": "A fine ferret. The landlord pays up gladly.",
            "mild_success": "It's more of a heroic sausage, but it's accepted.",
            "mild_failure": "The legs are all on one side.",
            "failure": "It looks exactly like the landlord. She's noticed.",
            "critical_failure": "The paint runs overnight into something nobody will walk under.",
            "checks": {"happiness": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "failure_effects": {"happiness": -15},
            "critical_success_sets": {"flags": ["mood_inspired"]},
        },
        {
            "label": "Let the regulars vote",
            "description": "Democracy.",
            "critical_success": "The vote is unanimous and joyful, and you're carried out to hang it.",
            "success": "A sensible design that everyone likes.",
            "mild_success": "A compromise ferret with a crown and a hat.",
            "mild_failure": "The vote is still going at closing.",
            "failure": "A fight breaks out over whether ferrets can drown.",
            "critical_failure": "The council hears about the vote and demands a form for every ballot.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Nail the old one back",
            "description": "If it's not broken, don't fix it.",
            "critical_success": "Behind the old sign you find an envelope of notes, long forgotten. The landlord says keep it.",
            "success": "Good as old. Nobody notices a thing.",
            "mild_success": "It's back, a little crooked.",
            "mild_failure": "It's back, upside down.",
            "failure": "It falls off again onto your foot.",
            "critical_failure": "It falls off onto the vicar's bicycle.",
            "difficulty": "easy",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
