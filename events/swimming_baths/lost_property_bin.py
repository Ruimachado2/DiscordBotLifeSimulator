# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_swim_lost_property_bin [swimming_baths/after_swim_lost_property_bin.py]: dig_to_the_bottom on a win (in 2 to 8 days)
#   after_swim_lost_property_bin_badly [swimming_baths/after_swim_lost_property_bin_badly.py]: dig_to_the_bottom on a loss (in 2 to 8 days)
# --- End of story links ---

# The Damp Lost Property Basket

EVENT = {
    "id": "swim_lost_property_bin",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Damp Lost Property Basket",
    "description": "You've left your towel behind. The only thing to hand is the leisure centre's lost property basket, which has not been emptied in living memory.",
    "options": [
        {
            "label": "Take the nicest towel",
            "description": "It has a dolphin on it.",
            "critical_success": "It's the softest towel on earth and has nobody's name in it. It is yours now, and the finest thing you own.",
            "success": "A perfectly good towel. You are dry and nobody's the wiser.",
            "mild_success": "Dry, mostly, though it smells strongly of another family.",
            "mild_failure": "It's been sitting in something. You're dry in patches.",
            "failure": "The owner walks in as you're drying your ears with it.",
            "critical_failure": "It's a mascot costume's tail. You dry yourself with it in front of the mascot.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "net_lost_glove_saga",
                                "option": "return_it_to_the_real_owner",
                                "outcome": "win",
                            }
                        ]
                    },
                    "failure": "The owner walks in as you're drying your ears with it, and has read about you and the glove. 'Aren't you going to knock on doors for this one?'",
                },
            ],
        },
        {
            "label": "Dig to the bottom",
            "description": "Who knows what's down there.",
            "critical_success": "At the bottom is a purse with a reward card: the owner has waited since spring and is very generous.",
            "success": "You find your own towel from three years ago. A joyful reunion.",
            "mild_success": "You find one flipper and a strange sense of history.",
            "mild_failure": "You find something soft that you choose not to identify.",
            "failure": "The basket tips and you wear most of it home.",
            "critical_failure": "Something at the bottom holds your hand. You decline to discuss it.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "intelligence": "+XS",
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Drip dry",
            "description": "Stand by the hand dryer.",
            "critical_success": "You master the hand dryer so completely that others queue to learn.",
            "success": "Twenty minutes of rotating and you're perfectly dry and oddly relaxed.",
            "mild_success": "Your front is dry. Your back has other plans.",
            "mild_failure": "The dryer gives up after eight seconds, every time, for half an hour.",
            "failure": "You walk home damp and squeaking.",
            "critical_failure": "Your hair sets in the shape of the nozzle and stays that way all day.",
            "difficulty": "easy",
            "effects": {
                "stress": "-XS",
            },
        },
    ],
}
