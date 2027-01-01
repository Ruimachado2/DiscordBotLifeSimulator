# Full Moon

EVENT = {
    "id": "wolf_full_moon",
    "forms": ["werewolf"],
    "no_vote": True,
    # The change mends an injury, however the night goes: every option has
    # "-inj_any" (engine/injuries.py).
    "weight": 3,
    "title": "Full Moon",
    "description": (
        "The moon rises, fat and silver. Your skin itches. Your teeth feel "
        "too big for your mouth. Your clothes, sadly, do not survive.\n\n"
        "Anything that ached stops aching as you change.\n\n"
        "Nobody gets a vote tonight. The wolf is in charge."
    ),
    "options": [
        {
            "label": "Howl on the roof",
            "description": "All night. At full volume.",
            "critical_success": "Every dog in town joins in. Someone records it, releases it as a charity single and it goes straight to number one.",
            "success": "Your howling harmonises perfectly with a neighbour's car alarm. Someone records it. It's oddly beautiful.",
            "mild_success": "Your howl is lovely, but it's at 4am. Two neighbours weep with joy. The others just weep.",
            "mild_failure": "A neighbour throws a slipper at you. You take it home and chew it, which doesn't help your reputation.",
            "failure": "The neighbours set up a petition. It has 400 signatures by breakfast. Several are from dogs.",
            "critical_failure": "You howl so loudly the church bells answer. The whole village wakes, sees you on the roof and holds an emergency meeting about you in the street.",
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} passes a blanket up and joins in on the high notes. It's oddly beautiful.",
                    "mild_success": "{partner} leans out and asks you to howl a bit quieter. You compromise on a long, soft one. It still wakes the neighbours.",
                    "mild_failure": "{partner} pretends not to know you from the garden, in their dressing gown. The neighbours, sadly, know exactly who you are.",
                    "failure": "The neighbours set up a petition. {partner} signs it, twice.",
                },
            ],
            "checks": {"health": 1, "happiness": 1},
            "sets": {"flags": ["-inj_any"]},
            "failure_sets": {"flags": ["-inj_any"]},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M"},
            "standing": {
                "failure": {"neighbours": "-2"},
                "mild_failure": {"neighbours": "-1"},
                "mild_success": {"neighbours": "-1"},
            },
        },
        {
            "label": "Raid the butcher's",
            "description": "Sausages call to you.",
            "critical_success": "You eat forty sausages, leave exact change and a five-star review. The butcher names a sausage after you.",
            "success": "You eat forty sausages and leave the exact money on the counter. The butcher thinks it's a miracle.",
            "mild_success": "You eat well, but you're a few coins short on the counter. You owe the butcher a pound and an apology.",
            "mild_failure": "You eat one string of sausages and set off the alarm. You escape, but your fur is all over the CCTV, and a polite invoice follows.",
            "failure": "You wake up inside the butcher's freezer, wearing a string of sausages like a scarf. The butcher is very understanding, for a price.",
            "critical_failure": "You eat the butcher's prize-winning competition sausage and fall asleep in the window display. The whole high street sees you when the shutters go up.",
            "checks": {"health": 1, "intelligence": 1},
            "sets": {"flags": ["-inj_any"]},
            "failure_sets": {"flags": ["-inj_any"]},
            "money_lost": {"mild_success": "-XS", "success": "-XS", "critical_success": "-XS"},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"money": "-M", "health": -15},
        },
        {
            "label": "Chase cars down the high street",
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"]},
                    "success": "You catch the bin lorry, and some part of you checks its tax disc. The bin men give you a biscuit.",
                    "failure": "The bin lorry wins. Even as a wolf you know it had right of way. You spend the next day picking tea bags out of your fur.",
                }
            ],
            "description": "Every one of them. Especially the bin lorry.",
            "critical_success": "You overtake the bin lorry, a taxi and a speed camera. The police pin your photo on the station wall, out of sheer admiration.",
            "success": "You catch the bin lorry. You have no idea what to do with it. The bin men give you a biscuit.",
            "mild_success": "You catch the bin lorry, but it was on its way to the tip. You get home at dawn, triumphant and smelling like a landfill.",
            "mild_failure": "You chase a moped into a hedge. You win, technically, but the hedge was holly.",
            "failure": "The bin lorry wins. You spend the next day picking tea bags out of your fur.",
            "deadly": "Chased the bin lorry and caught it",
            "critical_failure": "You chase the bin lorry, and for the first time in wolf history, you catch it. It was reversing. The bin men are terribly sorry.",
            "checks": {"health": 1},
            "sets": {"flags": ["-inj_any"]},
            "failure_sets": {"flags": ["-inj_any"]},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25, "stress": 15},
        },
        {
            "label": "Curl up by the fire",
            "description": "Even wolves need a cosy night in.",
            "critical_success": "You curl up by the fire and sleep like a puppy. You wake up glossier, calmer and somehow younger.",
            "success": "You sleep in front of the fire like a giant hairy dog. It's the best night's sleep you've had in months.",
            "mild_success": "You sleep well, but a little too close to the fire. You wake up rested, with one very curly patch of singed fur.",
            "mild_failure": "You keep waking up to scratch behind your ear. By morning you're tired and the rug is mostly fur.",
            "failure": "You shed so much that the sofa now has its own beard.",
            "critical_failure": "You roll into the fireplace in your sleep and spend the rest of the night running round the garden with a smoking tail. So much for cosy.",
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "You sleep in front of the fire like a giant hairy dog, with {pet} curled up on top. Best sleep in months.",
                    "critical_success": "{pet} accepts you as one of their own. You both wake at noon in a heap of blankets, deeply happy.",
                    "failure": "{pet} takes exception to sharing the fire. You shed, they grumble, and the sofa now has its own beard.",
                },
            ],
            "checks": {"stress": -1},
            "sets": {"flags": ["-inj_any"]},
            "failure_sets": {"flags": ["-inj_any"]},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
        },
    ],
}
