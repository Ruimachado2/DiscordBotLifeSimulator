# The Chirp

EVENT = {
    "id": "home_smoke_alarm_chirp",
    "title": "The Chirp",
    "description": (
        "It is 3 a.m. Somewhere in the house, a smoke alarm is chirping. "
        "Once every forty seconds. Exactly long enough for you to almost "
        "fall asleep.\n\n"
        "You have checked every alarm. None of them are chirping. The chirp "
        "seems to move. Just now it came from inside the fridge."
    ),
    "options": [
        {
            "label": "Stack chairs to reach the ceiling",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "diy_ladder_wobble", "option": "top_step", "outcome": "loss"}
                        ]
                    },
                    "failure": "You and high places again. You land in the laundry basket, heavily and painfully.",
                },
            ],
            "description": "Three chairs and a stool. Stable enough.",
            "critical_success": "You reach the hidden alarm at the very top of the stairwell and pull out the battery in one triumphant move. The silence is glorious.",
            "success": "You find the chirping alarm hidden behind the curtain pole and silence it. Sweet, sweet sleep.",
            "mild_success": "You find it, but drop the battery down the stairs. It's quiet now, though, so you'll take it.",
            "mild_failure": "The chairs wobble, you grab the light fitting, and the light fitting comes with you.",
            "failure": "The tower of chairs collapses. You land in the laundry basket, heavily and painfully.",
            "critical_failure": "You fall off a tower of chairs hunting a chirp at 3 a.m. The chirp carries on without you.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Fell off a tower of chairs hunting a chirp at 3 a.m.",
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Follow the chirp with a torch",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "toaster_grudge",
                        ],
                    },
                    "mild_success": "You find it in the bread bin, where someone has clearly put it. From the kitchen, a soft click.",
                    "success": "The chirp is coming from the toaster. Crumbles has been doing impressions. You unplug it and sleep.",
                    "failure": "The chirp leads you into the garden, and the door clicks shut behind you. From inside, a toaster laughs.",
                    "mild_failure": "You follow it round the house twice before you notice it moves whenever Crumbles does.",
                },
            ],
            "description": "Methodical. Room by room.",
            "critical_success": "You track the chirp to a forgotten alarm in a box of Christmas decorations. You also find £20 and your favourite mug.",
            "success": "You track it down in the airing cupboard and take the battery out. Victory at 4 a.m.",
            "mild_success": "You find it at dawn. You get an hour's sleep. It's an hour.",
            "mild_failure": "You follow the chirp all night. It turns out to be a bird outside. It's been doing an impression.",
            "failure": "The chirp leads you into the garden, where the door locks behind you. You wait for morning in your pyjamas.",
            "critical_failure": "The chirp leads you to the neighbour's house. You're found in their kitchen with a torch. Explaining takes a while.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": 20},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Out-chirp it",
            "description": "Chirp back. Show it who is boss.",
            "critical_success": "You chirp so perfectly that the alarm goes quiet in respect. You sleep like a baby.",
            "success": "You and the alarm agree to stop fighting. It chirps once more, quietly, and gives up.",
            "mild_success": "The chirps slow down, but now you can't stop chirping. It's a habit. It's fine.",
            "mild_failure": "The alarm chirps back louder. You're in a chirping war now.",
            "failure": "Every alarm in the house joins in. It's a chirping choir. The neighbours bang on the wall.",
            "critical_failure": "You chirp so much that a family of starlings moves into your bedroom to join you.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Sleep in the car",
            "conditions": {"flags": ["item_car"]},
            "description": "No chirps in the car. Probably.",
            "critical_success": "The car is surprisingly comfy. You sleep eight perfect hours and wake to a beautiful sunrise over the bins.",
            "success": "You get a decent night's sleep in the car. A bit stiff in the morning, but rested.",
            "mild_success": "You sleep, sort of. Your neck makes a noise like a chirp when you turn your head.",
            "mild_failure": "The car alarm goes off at 4 a.m. You spend an hour trying to turn it off in your pyjamas.",
            "failure": "The car is freezing. You wake up shivering and grumpy, and the house is still chirping.",
            "critical_failure": "The car's low battery light starts chirping. You sit in the dark and accept your fate.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-S", "health": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
