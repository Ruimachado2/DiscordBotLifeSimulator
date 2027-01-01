# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_cliff_ironing [daredevils/after_dare_cliff_ironing.py]: iron_the_club_s_shirts_on_the_picnic_blanket on a loss (in 2 to 8 days)
# --- End of story links ---

# Extreme ironing: doing the laundry somewhere absolutely ridiculous.

EVENT = {
    "id": "dare_cliff_ironing",
    "title": "Extreme Ironing",
    "description": (
        "{name} has discovered extreme ironing: pressing shirts in the most dangerous places "
        "possible. The local club meets on a windy clifftop on Sundays. They have an ironing "
        "board, a very long extension lead and a basket of crumpled shirts.\n\n"
        "The club president hands you an iron. 'Creases are the enemy,' she says."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Iron a shirt dangling over the edge",
            "description": "For the photos. For the club. For the crisp collar.",
            "critical_success": "A perfect collar, crisp in a force-eight gale. Your photo makes the club calendar.",
            "success": "You iron a shirt over the drop, and it looks magnificent. The club cheers.",
            "mild_success": "A decent shirt, a little creased at the back. Respectable.",
            "mild_failure": "The wind takes the shirt, and the iron, and your hat.",
            "failure": "You slip and slide down a muddy slope with the board on top of you.",
            "critical_failure": "The extension lead comes unplugged, which would matter less if you weren't dangling from it. You go over the cliff still holding the iron. The shirt, the club agrees, was immaculate.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -25},
            "sets": {"personality": {"daring": "+1"}},
            "money_lost": {"mild_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_freshers_fair",
                                "option": "join_the_extreme_ironing_society",
                            }
                        ]
                    },
                    "success": "It comes back to you from the Extreme Ironing Society: collar first, don't look down. The club cheers.",
                    "mild_success": "A bit rusty since the freshers' fair, but a respectable shirt.",
                    "failure": "At the freshers' fair they made it look easy. You slide down a muddy slope with the board on top of you.",
                },
            ],
            "deadly": "Pressed for time on a clifftop",
        },
        {
            "label": "Iron while doing a handstand",
            "description": "A move only the masters attempt.",
            "critical_success": "Upside down, one-handed, flawless creases. The president bows to you.",
            "success": "You hold the handstand long enough for a sleeve. Very impressive.",
            "mild_success": "You do half a sleeve before toppling. It still counts in club rules.",
            "mild_failure": "You fall over and iron your own elbow.",
            "failure": "You topple into the gorse bush with the iron still on.",
            "critical_failure": "You set the gorse on fire and the club is banned from the clifftop until it stops smoking.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -20, "social": "-S"},
            "critical_failure_effects": {"social": -30, "stress": 20},
        },
        {
            "label": "Iron the club's shirts on the picnic blanket",
            "description": "Extreme-ish. Safe-ish.",
            "critical_success": "The club say you have the best technique they've ever seen, cliff or no cliff. You're made treasurer.",
            "success": "You do a lovely pile of shirts. The club is grateful and you go home with new friends.",
            "mild_success": "Some good shirts, some scorched. People are kind about it.",
            "mild_failure": "The club thinks you're not taking it seriously.",
            "failure": "You scorch the president's lucky shirt.",
            "critical_failure": "You're sent home for the day for 'ironing like a coward'.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Make the tea instead",
            "description": "Every club needs a tea maker.",
            "critical_success": "Your tea is legendary. The club names a prize after you: the Golden Teapot.",
            "success": "Everyone loves the tea. You're invited back next week.",
            "mild_success": "Decent tea. It's windy, so it's mostly lukewarm.",
            "mild_failure": "The wind blows the milk away.",
            "failure": "You plug the kettle into the iron's lead and fuse everything.",
            "critical_failure": "You spill the tea on the president's shirt basket. Every shirt needs washing again, at your expense.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"happiness": -20},
            "money_lost": {"critical_failure": -60},
        },
    ],
}
