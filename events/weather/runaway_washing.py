# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wx_pants_flag [weather/pants_flag.py]: give_chase on high failure (in 2 to 6 days)
# --- End of story links ---

# Gale Warning on Washing Day

EVENT = {
    "id": "wx_runaway_washing",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Gale Warning on Washing Day",
    "description": "A wind has got up out of nowhere and taken your washing. Your largest pair of pants is last seen heading for the town hall at some height.",
    "options": [
        {
            "label": "Give chase",
            "description": "Those are your good ones.",
            "critical_success": "You leap, catch them mid-air and the watching crowd gives you a standing ovation and a whip-round.",
            "success": "You recover the lot, breathless and triumphant.",
            "mild_success": "You get most of it back. One sock is gone for ever.",
            "mild_failure": "You catch them as they land on the vicar.",
            "failure": "They snag on the town hall flagpole, where they fly for a week.",
            "critical_failure": "You follow them over a wall into a cactus display. You pay for the cactus.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-M",
                "health": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "mild_success": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Deny they're yours",
            "conduct": "shifty",
            "description": "Never seen them.",
            "critical_success": "Someone else claims them, with pride. You walk away free, and they were old anyway.",
            "success": "Your face gives away nothing. The mystery remains unsolved.",
            "mild_success": "Most people believe you.",
            "mild_failure": "Your name is sewn inside.",
            "failure": "They land back at your feet, affectionately, in front of everyone.",
            "critical_failure": "A photograph of them, captioned with your name, is still on the newsagent's door.",
            "checks": {
                "social": 1,
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-M",
            },
            "money_lost": {
                "mild_success": "-XS",
                "mild_failure": "-XS",
            },
            "critical_failure_sets": {
                "flags": ["mood_humiliated"],
            },
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "wx_pants_flag"}]},
                    "success": "After the flagpole business you've had practice. Your face gives away nothing.",
                    "failure": "The whole town has seen that pair on a flagpole. They land at your feet and everyone knows.",
                },
            ],
        },
        {
            "label": "Let the wind have them",
            "description": "Buy new ones.",
            "critical_success": "A week later they return, washed, ironed and with a banknote in the waistband.",
            "success": "You treat yourself to new ones and feel like a new person.",
            "mild_success": "The new ones itch.",
            "mild_failure": "The new ones are two sizes out.",
            "failure": "The wind comes back for the replacements.",
            "critical_failure": "The wind keeps coming. You're down to one sock and a tea cosy.",
            "effects": {
                "happiness": "+S",
                "money": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_pants_flag",
                                "option": "claim_them_as_a_civic_gift",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "The town hall has had one pair off you already. You treat yourself to new "
                    "ones and feel like a new person.",
                    "failure": "The wind comes back for the replacements. The council has started to expect "
                    "it.",
                }
            ],
        },
    ],
}
