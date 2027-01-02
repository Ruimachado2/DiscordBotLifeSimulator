# Chief of Confetti

EVENT = {
    "id": "wed_chief_of_confetti",
    "stages": ["teen", "young_adult"],
    "title": "Chief of Confetti",
    "description": "You have been handed a sack of confetti the size of a small sheep and one instruction: 'when they come out'. The church hall has two doors.",
    "options": [
        {
            "label": "Pick a door and stay there",
            "key": "pick_a_door_and_commit",
            "description": "Fifty-fifty.",
            "critical_success": "Right door, perfect gust. The photo ends up framed in the chip shop.",
            "success": "They step out into a flawless paper blizzard.",
            "mild_success": "You catch them with about half of it. It still looks nice.",
            "mild_failure": "You pick the wrong door and have to sprint round with leaking pockets.",
            "failure": "You drench the vicar, who has been very patient until now.",
            "critical_failure": "The whole sack goes in one lump and takes the bride's hat off.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_chief_of_confetti",
                                "option": "pick_a_door_and_commit",
                                "outcome": "loss",
                            },
                        ],
                    },
                    "success": "You've learnt about doors the hard way. They step out into a flawless paper blizzard.",
                    "failure": "It's the other door this time. You still manage to drench the vicar.",
                },
            ],
        },
        {
            "label": "Rig the porch",
            "description": "A bucket, some string and big plans.",
            "critical_success": "Your contraption works so well that two more couples ask to borrow it.",
            "success": "One tug and it snows confetti. Very clever.",
            "mild_success": "It goes off slightly early, onto a delighted small child.",
            "mild_failure": "The string snaps. You throw it by hand, apologising.",
            "failure": "The bucket comes down with the confetti.",
            "deadly": "Brought down a church porch with a bucket of confetti",
            "critical_failure": "The porch comes down with the bucket, and you're holding the string underneath. You are found beneath forty kilos of slate and a very pretty layer of pastel paper.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "social": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Sweep it all up after",
            "description": "Be the hero nobody thanks.",
            "critical_success": "Somebody does thank you, and slips you a note for your trouble.",
            "success": "The pavement is spotless and the council writes to say so.",
            "mild_success": "You get most of it. The rest is now part of the road.",
            "mild_failure": "The wind takes it back off you, twice.",
            "failure": "A sneeze undoes an hour of sweeping.",
            "critical_failure": "You sweep up an heirloom earring with the confetti and bin the lot. Guess who has to replace it.",
            "difficulty": "easy",
            "effects": {"fitness": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
