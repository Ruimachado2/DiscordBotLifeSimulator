# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_goose_stampede [freak_accidents/after_freak_goose_stampede.py]: become_the_goose on a win (in 2 to 8 days)
#   after_freak_goose_stampede_badly [freak_accidents/after_freak_goose_stampede_badly.py]: become_the_goose on a loss (in 2 to 8 days)
# --- End of story links ---

# A bag of bread at the park pond triggers a full goose stampede.

EVENT = {
    "id": "freak_goose_stampede",
    "faction": "geese",
    "title": "Stampede at the Duck Pond",
    "description": (
        "You only opened the bag of bread. That's all. But somewhere across the park a horn "
        "has sounded (it was a goose) and now four hundred geese are coming over the hill in "
        "a single honking wave. The ground is shaking. A swan is directing them.\n\n"
        "You are still holding the bread."
    ),
    "options": [
        {
            "label": "Throw the bread and run",
            "description": "Give them what they want and run for it.",
            "critical_success": "You throw the bread as far as you can. The geese turn and chase it, and you jog away whistling.",
            "success": "The bread buys you just enough time to reach the bandstand. Safe, breathless and honked at.",
            "mild_success": "Most of them go for the bread. One doesn't, and it follows you home, but you make it.",
            "mild_failure": "The bread falls at your feet. So does the stampede.",
            "failure": "You trip over a goose, then another, then the whole flock walks over you in an orderly line.",
            "critical_failure": "The bread lands on your head. The geese take it as a personal insult, and they never forget.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"stress": "-S", "fitness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Trampled by four hundred geese over half a loaf",
            "critical_failure_sets": {"flags": ["wanted_geese"]},
        },
        {
            "label": "Climb the nearest tree",
            "description": "Geese can fly, but they're lazy about it.",
            "critical_success": "You're up the oak in seconds. The geese circle below, then leave in disgust. You have a lovely view.",
            "success": "You scramble up a tree and wait it out. They honk at you for an hour, then go home.",
            "mild_success": "You get halfway up. A goose holds your shoe hostage, but you're safe.",
            "mild_failure": "The branch breaks. You land in the middle of the geese, who are surprised but recover fast.",
            "failure": "You fall from quite high, onto a goose, who is furious.",
            "critical_failure": "You climb very high. The swan climbs higher.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Fell out of an oak while hiding from geese",
        },
        {
            "label": "Become the goose",
            "description": "Flap your arms. Honk. Believe it.",
            "critical_success": "The flock accepts you as their new leader. You lead them peacefully into the pond and walk away a legend.",
            "success": "Your honk is convincing. They thunder past, nodding politely.",
            "mild_success": "They're not fooled, but they're confused enough to leave you alone.",
            "mild_failure": "A goose challenges you to a honking contest and you lose badly. Peck, peck, peck.",
            "failure": "They're insulted. Very insulted. You're pecked across most of the park.",
            "critical_failure": "They accept you as one of their own and make you swim the pond in November.",
            "text_variants": [
                {
                    "conditions": {"flags": ["goose_lodger"]},
                    "success": "Your lodger has taught you the accent, mostly by complaining. They thunder past, nodding politely.",
                    "critical_success": "You honk a phrase you learned through the bathroom door. Four hundred geese stop and ask after your lodger.",
                    "failure": "You honk something your lodger says every morning. It turns out to be very rude.",
                },
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -20, "social": "-S"},
        },
        {
            "label": "Lie very still on the grass",
            "description": "Play dead. They'll step around you. Surely.",
            "critical_success": "Four hundred geese step neatly around you. One leaves a feather on your chest like a medal.",
            "success": "They go round you like water round a stone. Damp, but unharmed.",
            "mild_success": "Only a few of them step on you, and they're quite light.",
            "mild_failure": "They step on you. All of them. Bruises in the shape of feet.",
            "failure": "They mistake you for a nest and sit on you for an hour.",
            "critical_failure": "They take your wallet. You didn't know geese did that.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15, "money": "-S"},
        },
        {
            "label": "Blow the tuba",
            "description": "Yours, as far as anyone knows.",
            "critical_success": "One vast note. Four hundred geese sit down and then applaud.",
            "success": "The flock halts, confers and turns round, deeply impressed.",
            "mild_success": "They stop, but they want another.",
            "mild_failure": "It makes a noise like a challenge.",
            "failure": "No sound comes out. The swan is not impressed.",
            "critical_failure": "You have just sounded the goose for 'charge'.",
            "conditions": {
                "happened": [
                    {
                        "event": "bus_tuba_owner",
                        "option": "pretend_you_ve_never_seen_a_tuba",
                        "outcome": "critical_success",
                    }
                ]
            },
            "effects": {"happiness": "+M", "stress": "-S"},
            "difficulty": "hard",
            "failure_effects": {"health": -15},
        },
    ],
}
