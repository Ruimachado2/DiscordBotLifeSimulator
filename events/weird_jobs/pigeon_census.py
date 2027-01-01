# The Pigeon Census

EVENT = {
    "id": "job_pigeon_census",
    "faction": "council",
    "stages": ["teen", "young_adult"],
    "title": "The Pigeon Census",
    "description": (
        "The council has hired you as an Official Pigeon Enumerator. "
        "Your job is to count every pigeon in the town square, write down its name and "
        "ask it a short questionnaire about local services.\n\n"
        "You have a clipboard, a hi-vis tabard and a very small pencil. The pigeons are "
        "already organising."
    ),
    "options": [
        {
            "label": "Count them one by one",
            "description": "Thorough, methodical, endless.",
            "critical_success": "Your count is so accurate the council uses it to plan a new bus route. The pigeons give you a small round of applause.",
            "success": "You count 1,204 pigeons and the council is delighted. You're paid a bonus in council vouchers and a commemorative mug.",
            "mild_success": "You count 600 before realising they've been walking in a circle round the fountain. You call it an estimate.",
            "mild_failure": "Every time you count them, a different number. You suspect a lot of them are the same pigeon in a hat.",
            "failure": "The pigeons fly off as one at the exact moment you finish. The final count is zero. The council is concerned.",
            "critical_failure": "The pigeons count you instead. Their questionnaire is much more personal than yours.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "intelligence": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_lecture_hall_pigeon",
                            },
                        ],
                    },
                    "success": "Pigeon number one went to your tariff lectures. He organises the rest into a queue and you're done by noon.",
                    "mild_success": "The pigeon from your economics lectures helps, when he isn't correcting you.",
                    "failure": "The pigeon from your lectures tells the others all about tariffs. They leave as one.",
                },
            ],
        },
        {
            "label": "Bribe them with bread",
            "description": "They'll line up for a crust.",
            "critical_success": "The pigeons form an orderly queue, give their names and sign a petition for a new bench. Democracy has never been so feathered.",
            "success": "One loaf and they line up beautifully. You finish by lunchtime and spend the afternoon in the park.",
            "mild_success": "The pigeons line up, but so do the seagulls, who aren't on the form and won't leave.",
            "mild_failure": "The bread attracts every pigeon in the county. Your count now includes birds from three towns.",
            "failure": "A riot breaks out over a single crust. You're found under a bench, covered in feathers, clipboard lost.",
            "critical_failure": "The pigeons declare you their bread-bringer for life. Every morning you wake to two hundred of them on your windowsill.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Make the numbers up",
            "description": "Who's going to check? The pigeons?",
            "critical_success": "Your made-up number turns out to be exactly right. The council promotes you to Head of Wildlife Counting.",
            "success": "You write '842' and go for an ice cream. The council is delighted with your 'nice round figure'.",
            "mild_success": "Nobody checks, but you feel a bit guilty every time a pigeon looks at you. Which is constantly.",
            "mild_failure": "Your figure is challenged by a retired man who has been counting the pigeons himself, for forty years, as a hobby.",
            "failure": "The pigeons check. One of them is an auditor. You're sacked by a strongly worded letter, delivered by air.",
            "critical_failure": "Your fake census becomes the basis for a pigeon tax. The pigeons know it was you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
