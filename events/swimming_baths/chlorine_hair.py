# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_galas_length [swimming_baths/galas_length.py]: swim_all_forty on a win (next day)
# --- End of story links ---

# The Green Hair

EVENT = {
    "id": "swim_chlorine_hair",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Green Hair",
    "description": "You catch your reflection in the changing room mirror. All those sponsored lengths have turned your hair a confident shade of green.",
    "after": {
        "event": "swim_galas_length",
        "option": "swim_all_forty",
        "outcome": "win",
        "in_days": 1,
    },
    "options": [
        {
            "label": "Be proud of it",
            "key": "own_it",
            "description": "Green is in.",
            "critical_success": "By the weekend half the town has copied it. You're a style leader.",
            "success": "People love it. You keep catching yourself admiring you.",
            "mild_success": "Some love it. Others ask if you're feeling all right.",
            "mild_failure": "It's patchy, and people assume you lost a bet.",
            "failure": "A frog takes you for a relative and follows you home.",
            "critical_failure": "The local paper runs your photo under the words Has This Gone Too Far.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "critical_success_sets": {
                "flags": ["mood_viral"],
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "label": "Scrub it with ketchup",
            "description": "You read it somewhere.",
            "critical_success": "Your hair comes out glossier than it has ever been. You bottle the method.",
            "success": "It works. You smell like a chip shop, briefly.",
            "mild_success": "Mostly gone, apart from a mossy tuft.",
            "mild_failure": "Now it's green and sticky.",
            "failure": "It turns a brownish colour with no name.",
            "critical_failure": "Green, red and permanent: you look like a walking Christmas decoration.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "money": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Wear a swim cap everywhere",
            "description": "Indefinitely.",
            "critical_success": "The cap becomes your signature and people treat you with mysterious respect.",
            "success": "Nobody knows. The green fades in secret.",
            "mild_success": "It works, though your ears are squashed all week.",
            "mild_failure": "The cap leaves a red ridge across your forehead.",
            "failure": "The cap pings off in a quiet moment, revealing all.",
            "critical_failure": "The cap fuses to your hair and comes off with some of it.",
            "difficulty": "easy",
            "effects": {
                "stress": "-XS",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
    ],
}
