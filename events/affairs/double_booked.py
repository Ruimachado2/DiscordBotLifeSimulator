# Double Booked: the partner and a lover both want the same evening

EVENT = {
    "id": "affair_double_booked",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": ["dating", "married"],
        "lovers": {"min": 1},
        "flags": ["-open_relationship"],
    },
    "title": "Double Booked",
    "description": (
        "It's {partner}'s birthday dinner tonight. It is also {lover}'s big "
        "night: their first ever stand-up gig, and you promised to be in "
        "the front row.\n\n"
        "The restaurant and the comedy club are twenty minutes apart. "
        "You own one shirt that is good enough for both."
    ),
    "options": [
        {
            "label": "Go to both",
            "description": "Starter, gig, main course. It's all about timing.",
            "critical_success": "You time it perfectly: soup, the whole gig, back before the mains. {partner} thinks you're attentive, {lover} thinks you're devoted. You are exhausted.",
            "success": "You sprint between the two all night. Nobody notices a thing, apart from your heart rate.",
            "mild_success": "You make it to both, sort of. You miss the cake and the end of the jokes, but everyone still likes you.",
            "mild_failure": "You turn up at the gig with birthday cake on your shirt. {lover} works it out and ends things.",
            "failure": "You miss most of the gig. {lover} spots you leaving early and ends things in the car park.",
            "critical_failure": "The comedian, {lover}, does ten minutes about a partner who keeps leaving for 'phone calls'. You're in the front row. They end it on stage, to huge applause.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "+M"},
            "failure_effects": {"happiness": "-M", "stress": 20},
            "failure_sets": {"lovers": "-1"},
            "critical_failure_effects": {"happiness": -35, "social": -30},
        },
        {
            "label": "Go to {partner}'s dinner",
            "description": "Birthdays come first. {lover} will understand.",
            "critical_success": "A wonderful dinner, and {lover} texts you a recording of the gig, plus a heart. Everyone wins.",
            "success": "Lovely dinner. {lover} is a bit sulky, but gets over it.",
            "mild_success": "Nice dinner. {lover} sends a single, thoughtful 'k'. It'll pass.",
            "mild_failure": "{lover} doesn't take it well and ends things by text during dessert.",
            "failure": "{lover} ends things by text during the toast. You read it out loud by mistake.",
            "critical_failure": "{lover} ends things, then turns up at the restaurant to say so in person. They leave before {partner} gets back from the loo. Just.",
            "text_variants": [
                {
                    "conditions": {"flags": ["partner_forgave"]},
                    "success": "Lovely dinner. {partner} has been watching your phone ever since the last time, so you leave it in your coat. {lover} is a bit sulky, but gets over it.",
                    "mild_success": "You get through dinner, under observation. {lover} will forgive you by Friday.",
                    "failure": "{partner} is watching your phone, as they have since last time. {lover} ends things by text during the toast.",
                }
            ],
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"lovers": "-1"},
        },
        {
            "label": "Go to {lover}'s gig",
            "conduct": "shifty",
            "description": "Fake an emergency. On a birthday.",
            "critical_success": "The gig is brilliant and {partner} was happy to have friends round for dinner instead. You get away with it completely.",
            "success": "The gig is great. {partner} is annoyed about the 'emergency', but believes it.",
            "mild_success": "The gig is fine. {partner} believes in the 'emergency', but you're buying a very big present.",
            "mild_failure": "{partner} is hurt and goes quiet. Nothing is said, but it's noticed.",
            "failure": "{partner} spends the evening alone and starts wondering where you really go on Thursdays.",
            "critical_failure": "{partner} sees the gig poster on the way home. It has {lover}'s face on it, and, in the crowd photo, yours.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 25, "happiness": "-S"},
            "money_lost": {"mild_success": "-S"},
        },
        {
            "label": "Fake a cold and stay home",
            "conduct": "shifty",
            "description": "The easy way out. Very comfy.",
            "critical_success": "Both of them bring you soup. At different times. Thankfully.",
            "success": "Both of them send get-well texts. You watch telly in a blanket.",
            "mild_success": "Both believe you, more or less. The blanket is lovely.",
            "mild_failure": "Both are a bit put out. The blanket is still lovely.",
            "failure": "Both are cross and both want to bring you soup. At the same time. You hide.",
            "critical_failure": "You catch a real cold out of guilt. Both of them are too cross to bring soup.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
