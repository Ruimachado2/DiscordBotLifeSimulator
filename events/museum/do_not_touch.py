# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mus_second_button [museum/second_button.py]: press_it on a big win (in 4 to 12 days)
# --- End of story links ---

# Do Not Touch the Button

EVENT = {
    "id": "mus_do_not_touch",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Do Not Touch the Button",
    "description": "In the industry room there's a big red button under a card reading DO NOT PRESS. There is no explanation and no guard.",
    "options": [
        {
            "label": "Press it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_second_button",
                                "option": "press_it_too",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've done the blue one, so the red one holds no fear. A little model mill whirrs into life.",
                    "failure": "The blue button made you cocky. You're sprayed with a century of boiler water.",
                },
            ],
            "description": "It's a button. It wants pressing.",
            "critical_success": "An old music machine that has been silent since 1961 starts to play. The town cries happy tears and you're a local hero.",
            "success": "A little model mill whirrs into life. Everyone is charmed.",
            "mild_success": "Something clunks far below, then a small light comes on.",
            "mild_failure": "A klaxon sounds until the curator finds the right shoe to hit it with.",
            "failure": "You're sprayed with a century of boiler water.",
            "critical_failure": "Something very large in the basement wakes up grumpy and takes the electricity with it. You're named in the newsletter.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
            "failure_effects": {
                "stress": 20,
            },
            "failure_sets": {
                "flags": [
                    "mood_soggy",
                ],
            },
        },
        {
            "label": "Read the small print",
            "description": "There's always small print.",
            "critical_success": "The small print reveals a reward for the first person to read it in sixty years. It's in an envelope behind the card.",
            "success": "You learn the history of the button and can bore people with it for life.",
            "mild_success": "The small print is mostly smudged, but interesting.",
            "mild_failure": "The small print says DO NOT READ.",
            "failure": "You lean in too close and your nose presses the button.",
            "critical_failure": "You read all of it aloud. It was a magic spell that calls the Health and Safety man.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Walk away",
            "description": "Heroically.",
            "critical_success": "Your restraint is noticed by the curator, who has been hiding to watch. She gives you a badge.",
            "success": "You walk away with your dignity and all your eyebrows.",
            "mild_success": "You walk away, then think about it all day.",
            "mild_failure": "A small child presses it behind you and points at you.",
            "failure": "You walk away backwards, to be safe, into an old butter maker.",
            "critical_failure": "You can't stop yourself turning round. Your scarf catches the button.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "+XS",
                "happiness": "+S",
            },
        },
        {
            "label": "Check the volunteers' logbook",
            "description": "Somebody must have written it down.",
            "conditions": {"flags": ["mus_volunteer"]},
            "critical_success": "The 1961 entry explains everything, and has a pound note pressed in it, worth a fortune to a collector.",
            "success": "'Do not press. Oil first.' You oil it, press it and it purrs.",
            "mild_success": "The entry says 'ask Ron'. You leave the button be.",
            "mild_failure": "Coffee has ruined the important page.",
            "failure": "You're so busy reading that you lean on the button.",
            "critical_failure": "The last entry is in your handwriting. You haven't written it yet.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
