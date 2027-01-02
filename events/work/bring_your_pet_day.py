# Bring Your Own Pet to Work

EVENT = {
    "id": "work_bring_pet_day",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "Bring Your Own Pet to Work",
    "description": "Bring Your Pet to Work Day has been announced and nobody has read the rules in small writing. The small writing says 'any pet, any size, any number'.\n\nThe lift is already full of someone's ferret.",
    "options": [
        {
            "label": "Bring your own pet",
            "description": "What could possibly go wrong?",
            "conditions": {"pets": {"min": 1}},
            "critical_success": "Your pet is promoted to Chief Morale Officer by the end of the day and gets a lanyard.",
            "success": "Your pet is a hit. People queue to pet it and bring snacks.",
            "mild_success": "Your pet is mostly good and only steals one sandwich.",
            "mild_failure": "Your pet sits in the boss's chair and refuses to leave. You have a brief meeting.",
            "failure": "Your pet hides under a desk and will not come out. You work on your knees until six.",
            "critical_failure": "Your pet shreds the quarterly report, then the boss's toupee. It is the best day your pet has ever had and the worst of your career.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "+S", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "pet_toaster",
                        ],
                    },
                    "success": "You bring Crumbles. It does crumpets for the whole floor and is offered a contract.",
                    "mild_success": "Crumbles is a hit until it trips the fuses. Still, everyone got toast first.",
                    "failure": "Crumbles takes one look at the office microwave and there's a stand-off. No work is done.",
                },
                {
                    "conditions": {
                        "cast": {
                            "hamster": {
                                "min": 1,
                            },
                        },
                    },
                    "success": "You bring {hamster}. He walks round the room like a big boss and somebody gives him a desk.",
                    "mild_success": "{hamster} attends one meeting, takes notes and leaves early.",
                    "failure": "{hamster} disappears into the server cupboard with his rucksack. The internet is down until five.",
                },
            ],
        },
        {
            "label": "Bring a pet you borrowed",
            "description": "The neighbour's cat. Mostly legal.",
            "critical_success": "The cat catches an actual mouse. You are a hero of the third floor.",
            "success": "The cat has a very good day and so do you. You return it with a thank-you card.",
            "mild_success": "The cat is fine and ignores everyone, as is its right.",
            "mild_failure": "The cat naps in a filing cabinet and cannot be found for hours.",
            "failure": "The cat bites a client. You are in the first of many meetings about it.",
            "critical_failure": "The cat is not the neighbour's cat. It is someone else's cat and they have followed you to work.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "social": "+XS", "stress": "+XS"},
        },
        {
            "label": "Work from the quiet corner",
            "description": "Let the zoo run itself.",
            "critical_success": "Your calm, quiet work is noticed by a director who wants more of it. You get a small thank-you.",
            "success": "You work in total peace with chaos all around you. Nobody even notices you.",
            "mild_success": "You get a lot done and wear earplugs.",
            "mild_failure": "The noise is awful and you finish late.",
            "failure": "A dog eats your headphones, then your lunch, then your desk plant. You are in a corner.",
            "critical_failure": "A parrot learns your boss's ringtone and uses it for six hours. You get the blame.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "money": "+XS"},
        },
        {
            "label": "Ring in sick with allergies",
            "description": "Technically true.",
            "critical_success": "You have a day of perfect peace and hear later that a goat was involved.",
            "success": "You rest, watch telly and eat toast. A good day.",
            "mild_success": "You get a day off. You feel a bit guilty, but not much.",
            "mild_failure": "You spend the day on the sofa and feel a bit guilty.",
            "failure": "Your sneezing is so convincing you start to believe it. You feel awful all day.",
            "critical_failure": "Your boss turns up at your door with a cat in a bag for 'allergy therapy'.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
