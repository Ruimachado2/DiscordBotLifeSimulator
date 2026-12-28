# Wrong Side of the Bed

EVENT = {
    "id": "rel_side_of_bed_swap",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "Wrong Side of the Bed",
    "description": (
        "You have slept on the left for as long as you have known {partner}. "
        "Tonight {partner} has announced they are 'trying the left' and "
        "refuses to move.\n\n"
        "They are already under the covers. They have a book. It looks like "
        "they have settled in for the long term."
    ),
    "options": [
        {
            "label": "Take the right side with grace",
            "description": "Embrace change. Resent it quietly.",
            "critical_success": "The right side turns out to have a better view of the window and a draught-free pillow. You sleep like a king and {partner} is delighted to be right.",
            "success": "You sleep fine on the right, and are quietly impressed. {partner} says nothing, with the smugness of a winner.",
            "mild_success": "You sleep alright, though you wake up facing the wrong way and fall out once.",
            "mild_failure": "You can't sleep. Every sound is in the wrong ear.",
            "failure": "You step out of bed on the wrong side in the dark and stub a toe on the wardrobe. It is the wrong toe, too.",
            "critical_failure": "You wake up at 3am, forget where you are, and walk into the airing cupboard. It takes {partner} a while to find you.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Make a case for tradition",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rel_toothbrush_swap",
                                "option": "hold_a_formal_hearing",
                                "within_days": 30,
                            }
                        ]
                    },
                    "success": "Trained by the Toothbrush Hearing, you present exhibits, including the dent. {partner} moves back with a dramatic roll.",
                    "failure": "{partner} has also learnt from the Toothbrush Hearing, and has exhibits of their own.",
                }
            ],
            "description": "It was your side first. Present the evidence.",
            "critical_success": "Your speech about the dent in the mattress is so moving that {partner} swaps back and even warms your side first.",
            "success": "{partner} agrees the dent is yours and moves back, with a sigh and a dramatic roll.",
            "mild_success": "You agree to a trial of alternating weeks. It takes a week to remember whose turn it is.",
            "mild_failure": "{partner} says the dent is a sign the mattress needs replacing.",
            "failure": "You and {partner} have a long, polite argument that goes nowhere. You both sleep on your own edge.",
            "critical_failure": "The debate spills into the early hours. At 4am you find yourselves arguing about whose turn it is to do the recycling.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "happiness": "+XS"},
        },
        {
            "label": "Sleep on the sofa as a protest",
            "description": "Neither side is yours now.",
            "critical_success": "The sofa is wonderfully comfortable and you have the whole blanket. You have never slept so well and {partner} appears at dawn with tea and an apology.",
            "success": "The sofa is surprisingly good. {partner} brings you a blanket in the night, which feels like victory.",
            "mild_success": "The sofa is lumpy but quiet, and you wake up only a little cross.",
            "mild_failure": "The sofa has a spring where no spring should be. You spend the night rearranging.",
            "failure": "The sofa is too short and the blanket is a coat. You wake up with a cramp.",
            "critical_failure": "You wake up on the floor with a cushion on your face and a crick in your neck. {partner} was fine all night.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+XS", "stress": "+XS"},
        },
        {
            "label": "Suggest sleeping in the middle",
            "text_variants": [
                {
                    "conditions": {"children": {"min": 1}},
                    "success": "You meet in the middle and sleep surprisingly well, until {child} arrives at six to find out why nobody has a side any more.",
                    "failure": "{child} comes in too, and takes the middle. You both end up on the edges.",
                }
            ],
            "description": "Radical diplomacy.",
            "critical_success": "Sleeping in the middle brings you closer than you have been in months. You wake up wrapped around each other, smiling.",
            "success": "You both meet in the middle and sleep surprisingly well. It's rather lovely and nobody mentions it.",
            "mild_success": "You find the middle but there is a lot of elbow. Nobody complains out loud.",
            "mild_failure": "The middle is a cold, empty slope. You both roll in and then out again.",
            "failure": "Somebody snores into somebody's ear. You both blame the radiator.",
            "critical_failure": "In the night the mattress folds up in the middle with both of you in it. You wake up in a sandwich.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Let {pet} settle it",
            "description": "Whoever {pet} sleeps next to wins the left.",
            "critical_success": "{pet} stretches across the whole left side. You and {partner} share the right, very close, and neither of you complains.",
            "success": "{pet} picks your side. {partner} accepts the ruling with a sniff.",
            "mild_success": "{pet} sleeps at the bottom. You call it a draw.",
            "mild_failure": "{pet} picks {partner}. You suspect bribery.",
            "failure": "{pet} takes the book and the pillow and will not be moved.",
            "critical_failure": "{pet} has been sick on the left. Nobody wants it now.",
            "conditions": {"pets": {"min": 1}},
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
