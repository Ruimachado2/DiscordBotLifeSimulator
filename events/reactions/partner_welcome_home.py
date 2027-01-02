# The partner when the character comes home from far away.

EVENT = {
    "id": "reaction_partner_welcome_home",
    "reaction": "home",
    "followup_only": True,
    # Not from prison: they know perfectly well where you've been.
    "conditions": {
        "partner": ["dating", "married"],
        "not_happened": [{"event": "prison_arrival", "within_days": 20}],
    },
    "title": "Welcome Home",
    "description": (
        "You're back. {partner} meets you at the door, looks you up and down, and says: "
        "'Well? Where on earth have you BEEN?'\n\n"
        "You still smell faintly of somewhere else."
    ),
    "options": [
        {
            "label": "Tell them everything",
            "description": "Every strange, true detail.",
            "critical_success": "You tell the whole story over a takeaway. {partner} is gripped, laughs in all the right places, and says they want to come next time. You've missed them so much.",
            "success": "{partner} doesn't believe half of it, but loves the story. It's good to be home.",
            "mild_success": "{partner} listens, mostly. They stop paying attention during the bit about the customs officer.",
            "mild_failure": "The more you explain, the stranger it sounds. {partner} asks if you've had a bump on the head.",
            "failure": "{partner} thinks you made it all up to cover for something. It's a long night.",
            "critical_failure": "{partner} books you a brain scan. The scan is fine. The atmosphere at home is not.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Give them the souvenirs",
            "description": "You brought presents. Strange ones.",
            "critical_success": "The souvenir is perfect, and a bit magic. {partner} keeps it on the bedside table and says it hums them to sleep.",
            "success": "{partner} loves the souvenir, even though nobody can work out what it's for.",
            "mild_success": "{partner} says 'how unusual' and puts it on a high shelf.",
            "mild_failure": "The souvenir has gone bad in your bag.",
            "failure": "The souvenir is still alive. It escapes behind the fridge.",
            "critical_failure": "The souvenir is illegal here. Customs officers come round. {partner} makes them tea, glaring at you.",
            "checks": {"money": 1},
            "effects": {"happiness": "+M", "money": "-S"},
            "failure_effects": {"stress": "+S"},
            # "happened" needs every entry, so there's one variant for each way in
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_back_of_the_wardrobe",
                                "option": way_in,
                                "within_days": 30,
                            }
                        ]
                    },
                    "success": "{partner} loves the fist of finest Lintwold lint, and keeps it in a jar by the bed.",
                    "failure": "The souvenir is a Lintwold moth. It goes straight for {partner}'s best jumper.",
                }
                for way_in in (
                    "keep_walking_through_the_coats",
                    "go_in_with_a_torch_and_a_sandwich",
                )
            ],
        },
        {
            "label": "Just hug them",
            "description": "Explanations can wait.",
            "critical_success": "You hug for a long time. Neither of you says anything. It's the best homecoming you could ask for.",
            "success": "A long hug, a cup of tea, an early night. You're home.",
            "mild_success": "It's a nice hug. Then they ask again where you've been.",
            "mild_failure": "The hug is a bit stiff. They're cross you were gone, even if they're glad you're back.",
            "failure": "{partner} pulls back and says you smell of a foreign country. They're not wrong.",
            "critical_failure": "You hug them and they burst into tears, then into a rant about the bins, then into tears again. You were gone a long time. It'll take a while.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
