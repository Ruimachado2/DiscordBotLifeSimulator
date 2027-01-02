# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   camp_goose_manners [camping/goose_manners.py]: offer_them_the_pitch on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# Geese on Pitch Four

EVENT = {
    "id": "camp_geese_on_pitch_four",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Geese on Pitch Four",
    "description": "You return from the tap to find five geese sitting in a circle on your pitch. They have a booking form. It looks genuine.",
    "options": [
        {
            "label": "Show your own booking",
            "description": "Two can play at paperwork.",
            "critical_success": "Yours has a stamp and theirs doesn't. They bow, leave, and pay you a small sum for the inconvenience.",
            "success": "They compare forms for a long time, give in and waddle to pitch five.",
            "mild_success": "You agree to share. They get the flat half.",
            "mild_failure": "They eat your booking form while keeping eye contact.",
            "failure": "It turns out you're booked for next week.",
            "critical_failure": "They find a fault in your form and have you removed by the warden, who is visibly afraid of them.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["goose_lodger"],
                    },
                    "success": "You mention who you've got lodging at home. They exchange a look, pity you and move to pitch five.",
                    "mild_success": "Your lodger's name comes up. They agree to share, out of sympathy. You get the flat half.",
                },
            ],
        },
        {
            "label": "Shoo them",
            "description": "Flap your coat. Be big.",
            "critical_success": "You're so big that they say you're an honorary large thing and guard your tent all week.",
            "success": "Off they go, muttering. The pitch is yours.",
            "mild_success": "Four leave. One stays in your porch, staring.",
            "mild_failure": "They don't move. You stand there flapping until you feel silly.",
            "failure": "They honk for reinforcements and you spend the night in the recycling area.",
            "critical_failure": "You're chased round the whole field twice while campers rate your form out of ten.",
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+XS",
            },
            "failure_effects": {
                "health": -15,
                "stress": 15,
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["wanted_geese"],
                    },
                    "mild_failure": "They don't move. They know exactly who you are, and seem to have booked for that reason.",
                    "failure": "They already have your face on file. Reinforcements arrive and you spend the night in the recycling area.",
                },
                {
                    "conditions": {
                        "flags": ["item_goose_crown"],
                    },
                    "success": "You put on the pondweed crown before flapping. They bow and go.",
                    "failure": "You flap so hard the pondweed crown comes off. Bareheaded, you're just a person, and they call for more.",
                },
            ],
            "critical_failure_effects": {"health": -20, "social": -20},
        },
        {
            "label": "Offer them the pitch",
            "description": "Some fights aren't worth it.",
            "critical_success": "They're moved by your manners and leave a single golden egg cup, which a collector snaps up for far more than any egg cup should fetch.",
            "success": "They accept seriously. The warden gives you a much better pitch.",
            "mild_success": "You move beside the bins. It's peaceful, if fragrant.",
            "mild_failure": "They accept the pitch, and then your chair.",
            "failure": "They take the pitch, the tent and your good socks.",
            "critical_failure": "They assume you come with it, and make you fetch water until Sunday.",
            "difficulty": "easy",
            "critical_success_effects": {"money": 200},
            "effects": {
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Have a word in honk",
            "description": "You did well at the post office.",
            "critical_success": "Your accent is praised. They move off, and leave the pitch fee for you as a mark of respect.",
            "success": "A short, dignified exchange. They take pitch five and wish you a dry week.",
            "mild_success": "You agree on something. Possibly lunch.",
            "mild_failure": "Your honk has gone rusty. They ask you to repeat it, slowly, all evening.",
            "failure": "You've offered them your tent by mistake.",
            "critical_failure": "You say something about their mother. You of all people knew better.",
            "conditions": {
                "happened": [
                    {
                        "event": "post_geese_in_the_queue",
                        "option": "offer_to_translate",
                        "outcome": "big_win",
                    },
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
