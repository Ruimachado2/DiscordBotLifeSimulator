# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_flamingo_returns [seaside/flamingo_returns.py]: leave_it_in_the_shop on a loss (in 4 to 12 days); sail_it_out_to_sea on high failure (in 4 to 12 days)
# --- End of story links ---

# The Inflatable Flamingo

EVENT = {
    "id": "sea_flamingo",
    "title": "The Inflatable Flamingo",
    "description": (
        "A gigantic inflatable flamingo is going cheap at the beach shop. "
        "The shopkeeper says it has 'been back twice' and will not say from where."
    ),
    "options": [
        {
            "label": "Sail it out to sea",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_flamingo_returns",
                                "option": "make_friends_with_it",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Since that evening on your flamingo armchair, you know how to sit. A stately float and a gentle landing.",
                    "failure": "You thought you and flamingos had an understanding. This one throws you off and goes back alone.",
                },
            ],
            "description": "Lie back on your flamingo.",
            "critical_success": "You float like royalty past the pier as crowds wave, and wash up beside an ice cream you did not order.",
            "success": "A stately float and a gentle landing.",
            "mild_success": "You stay aboard for most of it.",
            "mild_failure": "It spins slowly all afternoon and so do you.",
            "failure": "The flamingo throws you off and returns to shore alone.",
            "critical_failure": "It heads for the horizon with real purpose.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"health": -15},
            "deadly": "Carried over the horizon by an inflatable flamingo.",
        },
        {
            "label": "Wear it along the prom",
            "description": "Around the middle.",
            "critical_success": "You start a craze. By teatime there are flamingos everywhere and you are their queen or king.",
            "success": "Children cheer. A man buys you a lolly.",
            "mild_success": "Some laughter, mostly kind.",
            "mild_failure": "You cannot get through the tea room door.",
            "failure": "A gust takes you sideways into the crazy golf.",
            "critical_failure": "A film of you wedged in a phone box is seen by simply everyone.",
            "critical_failure_effects": {"happiness": -30},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Leave it in the shop",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_flamingo_returns",
                                "option": "let_the_air_out",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You have flattened one of these before. You leave this one well alone and feel very wise.",
                    "critical_failure": "It follows you to the coach park. It seems to know what you did to the last one.",
                },
            ],
            "description": "It looked at you funny.",
            "critical_success": "The shopkeeper, relieved, gives you a free bucket, spade and a knowing handshake.",
            "success": "A wise choice. You feel it in your bones.",
            "mild_success": "You leave it, feeling a little sad.",
            "mild_failure": "It is in the window every time you pass.",
            "failure": "Someone else has a marvellous day on it in front of you.",
            "critical_failure": "It follows you to the coach park. Probably the wind.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
