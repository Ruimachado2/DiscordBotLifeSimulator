# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fair_toffee_apple [funfair/after_fair_toffee_apple.py]: bite_straight_in on a win (in 2 to 8 days)
# --- End of story links ---

# Toffee Apple Versus Teeth

EVENT = {
    "id": "fair_toffee_apple",
    "stages": ["teen", "adult", "senior"],
    "title": "Toffee Apple Versus Teeth",
    "description": (
        "The toffee apple you've been given has a shell like a bowling ball. The woman on the "
        "stall says nobody's beaten one since Easter."
    ),
    "options": [
        {
            "label": "Bite straight in",
            "description": "Just go for it.",
            "critical_success": "The shell smashes like glass. She rings a hand bell and you eat free for the rest of the fair.",
            "success": "A tremendous crack and a lovely apple inside. Victory.",
            "mild_success": "You get a corner off and call that a win.",
            "mild_failure": "Your jaw is stuck shut for most of an afternoon.",
            "failure": "A filling comes out with the toffee, and the dentist charges to put it back.",
            "critical_failure": "The apple wins. You wear it on your front teeth all the way to the dentist, who is very expensive about it.",
            "money_lost": {"failure": "-S", "critical_failure": -140},
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "fair_candyfloss", "option": "eat_the_whole_thing"}]
                    },
                    "success": "A tremendous crack. Teeth that survived the candyfloss can survive anything.",
                    "failure": "Your teeth had only just forgiven you for the candyfloss. Out comes a filling, and the dentist charges to put it back.",
                },
            ],
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Smash it on a wall",
            "description": "Work smarter.",
            "critical_success": "It breaks into perfect bite-sized gems that people queue to admire.",
            "success": "A crisp break. You eat it like a civilised person.",
            "mild_success": "Most of it survives, with only a bit of grit.",
            "mild_failure": "The apple rolls under the noisy engine.",
            "failure": "The wall chips. The apple doesn't.",
            "critical_failure": "The wall belongs to a man who was leaning on the other side of it, and he is very angry.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "intelligence": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_lifter_melon_show",
                                "option": "do_the_trick",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Why bother a wall? You put it between your elbows, think of the melon and the shell falls apart in neat pieces. The stall woman takes her hat off.",
                    "failure": "You try the melon trick on it. A toffee apple is not a melon, and you have two very sore elbows.",
                }
            ],
        },
        {
            "label": "Carry it about proudly",
            "description": "Never eat it. Just have it.",
            "critical_success": "It gleams so beautifully that a man offers good money for it as an ornament.",
            "success": "It's a lovely thing to hold, and nothing bad happens to your teeth.",
            "mild_success": "It's fine until the toffee starts to lean.",
            "mild_failure": "It sticks to your coat and stays there.",
            "failure": "A wasp decides it wants it, and follows you about.",
            "critical_failure": "It drops off the stick onto a small dog, and the owner will not be calmed.",
            "money_gained": {"critical_success": "+S"},
            "difficulty": "easy",
            "effects": {"stress": "-XS", "happiness": "+XS"},
        },
    ],
}
