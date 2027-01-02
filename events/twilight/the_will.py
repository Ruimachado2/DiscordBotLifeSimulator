# The Will
# Old age: deciding who gets what. Spending it all is the wild option.

EVENT = {
    "id": "twilight_the_will",
    "stages": ["senior"],
    "weight": 2,
    "once": True,
    "title": "Writing the Will",
    "description": (
        "A solicitor with very small glasses sits at your kitchen table. "
        '"Now then," she says, pen ready. "Who gets what?"\n\n'
        "You realise you've never really thought about it. You also "
        "realise the toaster is listening."
    ),
    "options": [
        {
            "label": "Leave it to the family",
            "conduct": "kind",
            "description": "Fair shares, no fuss.",
            "critical_success": "The family gather for Sunday lunch and toast your fairness. Even the cousins agree. A miracle.",
            "success": "It's done, signed and fair. You sleep very soundly that night.",
            "mild_success": "It's done, though your niece keeps asking who's getting the clock.",
            "mild_failure": "Word gets out, and three relatives you've never met start sending Christmas cards.",
            "failure": "The family argue about it while you're still alive and in the room.",
            "critical_failure": "The family argument becomes a feud. Two cousins aren't speaking, and they both blame you.",
            "text_variants": [
                {
                    "conditions": {"flags": ["manor_heir"]},
                    "success": "The manor, the teapot and the debts of an ancestor are all signed away fairly. You sleep very soundly that night.",
                    "critical_success": "You settle the manor so neatly that the portraits applaud. The solicitor asks if they're meant to do that.",
                    "failure": "The family argue about who gets the manor, and its ghost, while you're still alive and in the room.",
                },
            ],
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["will_written"]},
            "failure_sets": {"flags": ["will_written"]},
        },
        {
            "label": "Leave it all to the pet",
            "description": "The only one who never asked for anything.",
            "conditions": {"pets": {"min": 1}},
            "critical_success": "{pet} is now the richest animal in the county. A trust fund is set up. The press love it.",
            "success": "{pet} will be well looked after forever. {pet} seems unbothered.",
            "mild_success": "The solicitor sighs but writes it down. {pet} gets the lot.",
            "mild_failure": "The family find out and start being very nice to {pet}.",
            "failure": "Your nephew says the will isn't allowed, because {pet} can't sign. He has a point.",
            "critical_failure": "{pet} eats the will.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "-XS"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["will_written"]},
            "failure_sets": {"flags": ["will_written"]},
        },
        {
            "label": "Spend it all first",
            "description": "You can't keep it after you die.",
            "critical_success": "Cruises, cream teas and a hot-air balloon for your birthday. The best year of your life, and the bank account knows it.",
            "success": "You treat yourself to a cruise and a very nice coat. Worth every penny.",
            "mild_success": "You buy a fancy hat and some expensive cheese. It's a start.",
            "mild_failure": "You try to spend big but can't bear to pay full price for anything.",
            "failure": "You spend a fortune on a share of a holiday flat in a place that turns out not to exist.",
            "critical_failure": "You spend it all on a racehorse. It's a donkey in a costume.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You go back to the best place you saw on your travels, in a very nice coat. Worth every penny.",
                    "critical_success": "Your old backpacking hostel remembers you and names a bunk after you. You buy the whole building a drink.",
                    "failure": "You pay for a share of a holiday flat in a place you're sure you visited when you were young. It turns out not to exist.",
                },
            ],
            "checks": {"happiness": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "money": "-L"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Don't make a will at all",
            "description": "Let them sort it out.",
            "critical_success": "The solicitor laughs so hard she has to lie down. You become firm friends.",
            "success": "You send the solicitor away with a biscuit. Not today.",
            "mild_success": "You put it off. It's a problem for another year.",
            "mild_failure": "The thought nags at you in the night.",
            "failure": "Your family keep leaving will forms on your pillow.",
            "critical_failure": "The toaster drafts its own will, leaving itself everything. Nobody can prove it didn't.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
