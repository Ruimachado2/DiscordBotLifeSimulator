# The Wishing Well Returns Desk

EVENT = {
    "id": "super_wishing_well_returns",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Wishing Well Returns Desk",
    "description": (
        "You tossed a penny in the village wishing well and wished, to keep the peace on your street, for a decent parking space. "
        "It has been returned, with a small printed slip: 'Wish not fulfilled. Please retain "
        "receipt.'\n\n"
        "A hand has also come up out of the well, holding a tiny clipboard. It seems to want "
        "you to fill in a form."
    ),
    "options": [
        {
            "label": "Fill in the form",
            "description": "Name, date, nature of wish, reason for dissatisfaction.",
            "critical_success": "The form is accepted with a stamp. The next morning there's a space right outside your door, and the neighbours stand round it in silence, admiring it.",
            "success": "The hand takes the form and nods. A fine parking space opens up outside the shop the next day.",
            "mild_success": "The hand accepts it. Your wish is 'under review' and you get a space, but it is a mile from where you wanted.",
            "mild_failure": "You tick the wrong box and the hand sighs. You get a space, but only on Sundays.",
            "failure": "The form is rejected: 'insufficient detail'. The hand returns your penny and a stamped note saying 'try harder'.",
            "critical_failure": "The form is returned with a lengthy complaint about your handwriting. The well is closed to you for a week.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You've approved worse forms on the council. The hand reads your title and a space opens up by tea time.",
                    "failure": "The hand recognises the councillor who never fixed the well's little roof. 'Insufficient detail.'",
                    "critical_failure": "The hand passes up a petition about parking. It has your name at the top.",
                },
                {
                    "conditions": {"happened": [{"event": "frog_witch_parking"}]},
                    "success": "The hand checks your form against a list headed RESERVED: WITCH, and finds you a space that isn't on it.",
                    "failure": "Rejected. The hand points at a list headed RESERVED: WITCH. Your name is on a second list underneath.",
                },
            ],
        },
        {
            "label": "Wish for something smaller",
            "description": "A nice cup of tea, perhaps. Don't ask too much.",
            "critical_success": "A flask of perfect tea floats up from the depths, with a biscuit. The hand waves, almost warmly.",
            "success": "A decent cup of tea appears on the wall, steaming. It is not a miracle, but it's just what you needed.",
            "mild_success": "The tea comes, though a bit cold and tasting faintly of pennies.",
            "mild_failure": "The tea is delivered in a bucket. It's a lot of tea, and not very nice.",
            "failure": "The well sends back a single teabag, used. It's meant to be a joke.",
            "critical_failure": "The tea is sent up boiling hot and lands in your lap. The hand holds up a little card: 'Sorry'.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-XS"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Argue with the hand",
            "description": "You paid a whole penny, you know.",
            "critical_success": "The hand is so impressed by your tone that it files a complaint against the well on your behalf. A voucher floats up for 'distress'.",
            "success": "The hand reluctantly gives you a refund of two pennies. You feel quite powerful.",
            "mild_success": "You get an apology and a stern look. The hand writes your name down in case you come back.",
            "mild_failure": "The hand points at a sign that says 'No Refunds Under Any Circumstances' and sinks back down.",
            "failure": "The hand takes your penny back, plus another one for 'time wasted'.",
            "critical_failure": "The hand writes a note to every well in the county, and you're banned from them all for ever.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "money": "+XS"},
            "failure_effects": {"money": "-XS", "stress": "+S"},
        },
        {
            "label": "Just walk home",
            "description": "It's a penny. Let it go.",
            "critical_success": "The walk is lovely. You find a coin on the pavement, a bit bigger than a penny, and nobody wants it back.",
            "success": "A nice fresh walk, with birdsong and no parking worries. You get home feeling lighter.",
            "mild_success": "You get home slowly, a little damp, but the hand did not follow you.",
            "mild_failure": "You feel eyes on you for the whole walk, and a small wet clipboard seems to be tracking you.",
            "failure": "It rains and you have no umbrella. In the puddle, you spot a very small slip: 'We tried'.",
            "critical_failure": "You slip on the wet lane and drop your shopping in the village pond. The hand waves, helplessly.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"happiness": "-XS"},
            "money_lost": {"critical_failure": "-XS"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
