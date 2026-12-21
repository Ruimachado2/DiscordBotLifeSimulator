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
            "critical_success": "The sofa is wonderfully comfortable and the cat joins you. You have never slept so well and {partner} appears at dawn with tea and an apology.",
            "success": "The sofa is surprisingly good. {partner} brings you a blanket in the night, which feels like victory.",
            "mild_success": "The sofa is lumpy but quiet, and you wake up only a little cross.",
            "mild_failure": "The sofa has a spring where no spring should be. You spend the night rearranging.",
            "failure": "The sofa is too short and the cat is too heavy. You wake up with a cramp.",
            "critical_failure": "You wake up on the floor with the cat on your face and a crick in your neck. {partner} was fine all night.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+XS", "stress": "+XS"},
        },
        {
            "label": "Suggest sleeping in the middle",
            "description": "Radical diplomacy.",
            "critical_success": "Sleeping in the middle brings you closer than you have been in months. You wake up wrapped around each other, smiling.",
            "success": "You both meet in the middle and sleep surprisingly well. It's rather lovely and nobody mentions it.",
            "mild_success": "You find the middle but there is a lot of elbow. Nobody complains out loud.",
            "mild_failure": "The middle is a cold, empty slope. You both roll in and then out again.",
            "failure": "Somebody snores into somebody's ear. You pretend it was the cat.",
            "critical_failure": "In the night the mattress folds up in the middle with both of you in it. You wake up in a sandwich.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}
