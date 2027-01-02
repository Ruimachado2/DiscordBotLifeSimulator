# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_wx_first_nice_day [weather/after_wx_first_nice_day.py]: light_it_with_confidence on a loss (in 2 to 8 days)
# --- End of story links ---

# The First Nice Day in Ages

EVENT = {
    "id": "wx_first_nice_day",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The First Nice Day in Ages",
    "description": "For the first time in ages, it is nearly warm. By law, someone must now light a barbecue, and everyone is looking at you.",
    "options": [
        {
            "label": "Light it with confidence",
            "description": "You've seen it done.",
            "critical_success": "Perfect sausages, first go. Grown adults ask to be taught, and a butcher offers to sponsor you.",
            "success": "Everyone is fed, nobody is ill and the sun stays out.",
            "mild_success": "Black outside, pink inside, eaten politely.",
            "mild_failure": "It takes until dark to get a glow.",
            "failure": "Your eyebrows go up with the flames.",
            "critical_failure": "The fence catches fire, then the shed. The sun hides behind a cloud, embarrassed.",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {"critical_failure": -240},
        },
        {
            "label": "Lie in the sun instead",
            "description": "Let others do the hard work.",
            "critical_success": "You wake golden, rested and handed a plate with the best bits on.",
            "success": "A lovely doze on the grass.",
            "mild_success": "Lovely, apart from one pink ear.",
            "mild_failure": "You burn in the shape of the deckchair.",
            "failure": "You turn the colour of a post box.",
            "critical_failure": "You fall asleep with a ring doughnut on your stomach and have the mark for weeks.",
            "difficulty": "easy",
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "health": "-M",
            },
            "critical_failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Say you'd better fetch ice",
            "description": "And take your time.",
            "critical_success": "You come back with ice, a raffle win and everyone convinced you saved the day.",
            "success": "A pleasant stroll, and you return as the sausages do.",
            "mild_success": "The ice is mostly water by the time you arrive.",
            "mild_failure": "Every shop is out of ice and you buy frozen sprouts.",
            "failure": "You return to find them gone indoors, with the door locked.",
            "critical_failure": "You carry the bag against your chest the whole way and cannot feel it for an hour.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "money": "-XS",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Cook it on a coal shovel",
            "description": "The way train drivers did it.",
            "critical_success": "Breakfast, lunch and dinner off one shovel. The butcher asks if you do weddings.",
            "success": "Smoky, sizzling and perfect. Everyone wants to hold the shovel.",
            "mild_success": "It tastes faintly of coal. Some like that.",
            "mild_failure": "The handle gets too hot to hold.",
            "failure": "The sausages slide off one at a time into the grass.",
            "critical_failure": "The shovel had not been washed. Not once, since the days of steam trains.",
            "conditions": {
                "happened": [
                    {
                        "event": "bus_heritage_railway",
                        "option": "stoke_the_engine",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"social": "+L", "happiness": "+S"},
        },
    ],
}
