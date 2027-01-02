# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   diy_cactus_sofa [diy/cactus_sofa.py]: share_the_sofa on a win (in 3 to 9 days)
# --- End of story links ---

# Follows sharing the sofa with the cactus.

EVENT = {
    "id": "diy_film_night",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Cactus Picks the Film",
    "description": "It's Friday. Since you agreed to share the sofa, the cactus has taken that to mean every Friday, and it has the remote.",
    "after": {
        "event": "diy_cactus_sofa",
        "option": "share_the_sofa",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Watch its film",
            "description": "Three hours of desert.",
            "critical_success": "It's magnificent. You both cry at the same dune, and it puts out a flower.",
            "success": "A surprisingly moving evening.",
            "mild_success": "Long, but the company is good.",
            "mild_failure": "You ask when something happens.",
            "failure": "You fall asleep and it takes offence.",
            "critical_failure": "You fall asleep on it.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Fight for the remote",
            "description": "Oven gloves again.",
            "critical_success": "You win so gracefully that it respects you for good, and hands over the good cushion too.",
            "success": "The remote is yours. It sulks sweetly.",
            "mild_success": "You get the remote but not the batteries.",
            "mild_failure": "A long stalemate. The telly stays on the menu.",
            "failure": "It stings you through the glove.",
            "critical_failure": "The remote is now stuck full of spines, and so are you.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Invite the street",
            "description": "Make a night of it.",
            "critical_success": "It's the best attended film night the road has known, and the cactus is the star of it.",
            "success": "Friends, crisps and a very proud cactus.",
            "mild_success": "Two neighbours come and talk over the end.",
            "mild_failure": "Nobody comes. The cactus pretends not to mind.",
            "failure": "Somebody sits in its spot.",
            "critical_failure": "Somebody sits on it.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_the_ham",
                                "option": "feed_the_whole_street",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The street still remembers your ham, and lots of people come. The cactus is very proud.",
                    "failure": "They came expecting ham. There is no ham, and somebody sits in the cactus's spot.",
                },
            ],
        },
    ],
}
