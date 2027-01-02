# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   diy_wet_paint_visitors [diy/wet_paint_visitors.py]: peach on a win (in 2 days)
# --- End of story links ---

# Choosing a Paint

EVENT = {
    "id": "diy_paint_names",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Choosing a Paint",
    "description": "You've decided one wall needs painting. The shop offers 'Damp Biscuit', 'Municipal Sigh' and 'Aggressive Peach'.",
    "options": [
        {
            "label": "Go with Aggressive Peach",
            "description": "Live a little.",
            "critical_success": "The wall is magnificent. Visitors walk in, gasp and stand up straighter. A magazine asks to photograph it.",
            "success": "It's bold and it works.",
            "mild_success": "It's lovely by daylight and scary under a lamp.",
            "mild_failure": "You can see it with your eyes shut.",
            "failure": "It clashes with everything you own, including you.",
            "critical_failure": "The peach is so aggressive that it starts on the other walls overnight.",
            "key": "peach",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "money": "-XS"},
            "sets": {"flags": ["mood_inspired"]},
        },
        {
            "label": "Mix your own",
            "description": "All the leftover tins at once.",
            "critical_success": "You invent a colour nobody has seen before. The paint shop buys the recipe.",
            "success": "You make a rather lovely soft green.",
            "mild_success": "You make brown. A nice brown.",
            "mild_failure": "You make a grey that makes everyone tired and sad.",
            "failure": "The mixture fizzes and ruins your clothes.",
            "critical_failure": "The tin bursts. You, the floor and the ceiling are all the same ugly purple.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Leave it as it is",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_wallpaper_layers",
                                "option": "stick_the_corner_back_down",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_failure": "You stare at the wall and remember exactly what's under one corner of it.",
                },
            ],
            "description": "The wall never complained.",
            "critical_success": "While dusting it you find an old painted mural underneath, and a museum pays you handsomely for the right to show it.",
            "success": "You save a weekend and feel very wise.",
            "mild_success": "You leave it, but now you notice the scuffs.",
            "mild_failure": "You stare at the wall for so long it starts to bother you.",
            "failure": "You lean on it and discover someone else's paint was still wet.",
            "critical_failure": "The wall, upset at being ignored, drops all its wallpaper at once.",
            "difficulty": "easy",
            "critical_success_effects": {"money": 350},
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
