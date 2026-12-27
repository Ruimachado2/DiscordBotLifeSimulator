# Gym membership event: the chads sign the character up for a friendly flex-off.

EVENT = {
    "id": "gym_chads_flex_off",
    "title": "The Annual Friendly Flex-Off",
    "description": (
        "A clipboard is thrust under your nose by Tiny Desmond, who is wearing a sash. "
        'It says "GYM FLEX-OFF: ALL WELCOME (ESPECIALLY YOU)".\n\n'
        "There is a stage, a panel of judges, and a trophy shaped like a very proud biceps."
    ),
    "conditions": {"flags": ["item_gym"], "fitness": {"min": 40}, "rep": {"gym_chads": {"min": 1}}},
    "weight": 1.5,
    "options": [
        {
            "label": "Enter the flex-off",
            "description": "Strut your stuff.",
            "critical_success": "You win by a landslide. The trophy is huge, the crowd goes wild, and Bernadette pins a ribbon on you with watery eyes. They put your photo on the wall, next to the saints.",
            "success": "You come second, and the winner hugs you and says it should have been you. The trophy is shared, and so are the tears.",
            "mild_success": "You come mid-table, to a warm round of applause. A chad gives you a participation sash that says 'GOOD EFFORT'.",
            "mild_failure": "You pose, but the judges are distracted by Winston, who's having a moment. You come fifth, of five.",
            "failure": "You strain something mid-pose and exit the stage walking like a flamingo. They give you a standing ovation anyway.",
            "critical_failure": "You flex so hard that your shirt splits and the crowd gasps. Winston throws his own over you and carries you off like a hero.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"fitness": "+S", "happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
            "sets": {"rep": {"gym_chads": "+1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_fridge_lifters_belt"]},
                    "success": "You walk out wearing the fridge lifter's belt. A hush. You come second, and the winner asks if they may touch the buckle.",
                    "mild_success": "The belt gets a bigger cheer than you do. You don't mind at all.",
                    "failure": "The belt is so famous that the pressure gets to you. You exit walking like a flamingo.",
                }
            ],
        },
        {
            "label": "Be the cheerleader",
            "description": "Pom-poms are provided.",
            "critical_success": "Your cheering is so good that every contestant sets a personal best. The chads put you on shoulders and carry you through town.",
            "success": "You cheer so warmly that several contestants cry. A chad names you 'the heart of the gym'.",
            "mild_success": "You cheer politely. A chad later tells you 'it really helped', and you aren't sure it did.",
            "mild_failure": "You mix up the names and cheer for the wrong person all afternoon. He seems pleased.",
            "failure": "Your pom-pom hits a judge in the eye. They're fine, but there's a pause and an apology.",
            "critical_failure": "You cheer so loudly that you lose your voice, and then, in the finale, your balance. You are caught by seven bodybuilders.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_talent_scout",
                                "option": "offer_to_be_the_mascot",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your time in the dolphin suit taught you to caper. You cheer so warmly that several contestants cry.",
                    "failure": "You do your dolphin routine without the dolphin, and your pom-pom hits a judge in the eye.",
                },
            ],
        },
        {
            "label": "Just watch from the back",
            "description": "With a flapjack, naturally.",
            "critical_success": "You watch quietly and a chad leaves the stage mid-pose to give you a flower. You've never felt so seen.",
            "success": "A lovely afternoon. The chads wave at you from the stage between poses.",
            "mild_success": "You watch, and eat three flapjacks. It's a good show, in a damp sort of way.",
            "mild_failure": "You sit in the front row by mistake and get oiled by accident.",
            "failure": "You're picked as a volunteer to hold the trophy. It's heavier than it looks, and so is the attention.",
            "critical_failure": "You are mistaken for a judge and have to give scores. Every contestant is a 10. This causes a riot of joy.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-XS"},
        },
    ],
}
