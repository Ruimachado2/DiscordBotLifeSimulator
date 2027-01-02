# Starts the geese's hunt (data/wanted.py): the bread was theirs.

EVENT = {
    "id": "wanted_bread_of_the_geese",
    "faction": "geese",
    "title": "The Bread of the Geese",
    "description": (
        "A child at the park pond has dropped a whole bag of bread and run off crying. "
        "Twelve geese are walking towards it, slowly, in a line. You are much closer "
        "than the geese.\n\n"
        "It's very nice bread. Seeded. The geese have seen you see it."
    ),
    "options": [
        {
            "label": "Grab the bread and run",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_goose_crown"]},
                    "success": "You grab the bread and run, wearing your pondweed crown. Winning that crown didn't help you today. The geese don't follow. They know your face, and now they know you betrayed them.",
                    "failure": "The geese see the crown, see the bread and knock you into the pond very hard. A dog walker films it.",
                }
            ],
            "description": "It's seeded. You'll never get another chance.",
            "critical_success": "You snatch the bread, outrun the geese and eat the best sandwich of your life on the bus. From the pond behind you comes a long, terrible honk. The geese want you now.",
            "success": "You grab the bread and run. The geese don't follow. They don't need to. They know your face, and they can wait.",
            "mild_success": "You get half the bag before the lead goose bites your ankle. You escape, but the geese remember. You're wanted by the geese.",
            "mild_failure": "The geese reach the bread first and chase you round the pond twice.",
            "failure": "The geese knock you into the pond. A dog walker films it.",
            "critical_failure": "Twelve geese, one bag of bread, you in the middle. You'll be finding feathers in strange places for a week.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": "-M", "social": "-S"},
            "sets": {"flags": ["wanted_geese"]},
        },
        {
            "label": "Feed the geese politely",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_goose_crown"]},
                    "success": "The geese spot your pondweed crown and form an orderly queue. It's a lovely, rather formal moment.",
                    "failure": "A young goose doesn't recognise the crown and bites you. It is severely honked at afterwards.",
                }
            ],
            "description": "One slice each. Form an orderly queue.",
            "critical_success": "The geese bow to you, one by one. You think the pond has made you a knight.",
            "success": "The geese eat nicely and honk their thanks. It's a lovely moment.",
            "mild_success": "Most of the geese are polite. One isn't. You still have all your fingers.",
            "mild_failure": "The geese want the whole bag at once and they take it, with some of your sleeve.",
            "failure": "A goose bites you for being too slow with the bread.",
            "critical_failure": "The geese decide you ARE the bread. You run.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Return the bread to the crying child",
            "conduct": "kind",
            "description": "A hero's choice.",
            "critical_success": "The child's parents are so grateful they invite you to a barbecue. The geese, strangely, applaud.",
            "success": "The child stops crying and gives you a sticky thumbs-up. You feel like a good person.",
            "mild_success": "The child takes the bread without a word. Children!",
            "mild_failure": "You can't find the child. You end up holding a bag of bread, surrounded by geese.",
            "failure": "The child's parents think you're a weird stranger with bread. It's a long conversation.",
            "critical_failure": "The child screams 'BREAD THIEF' and points at you. The whole park turns round.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Back away from the geese",
            "description": "Slowly. No sudden moves.",
            "critical_success": "You back away so smoothly that the geese think you were never there. You're a master of sneaking.",
            "success": "You back away. The geese let you go. Wise.",
            "mild_success": "One goose follows you to the gate, then turns back. That was close.",
            "mild_failure": "You back into a bin. The noise sets the geese off.",
            "failure": "You trip over backwards. The geese honk with laughter.",
            "critical_failure": "You back away straight into the deep water. The geese stand on the edge in a neat line and honk every time you come up, until you don't come up again.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "deadly": "Backed into the park pond by geese",
        },
        {
            "label": "Mention the pitch at Buttercup Meadows",
            "description": "Surely that counts for something.",
            "critical_success": "Word had reached them. They give you the first slice and walk you home as an honoured friend.",
            "success": "There's a murmur, a nod, and they let you share the bag in peace.",
            "mild_success": "They've heard a different version, but let it go.",
            "mild_failure": "They've never heard of Buttercup Meadows.",
            "failure": "These are the geese who wanted pitch five.",
            "critical_failure": "They take the bread, then your shoes, in honour of the occasion.",
            "conditions": {
                "happened": [
                    {
                        "event": "camp_geese_on_pitch_four",
                        "option": "offer_them_the_pitch",
                        "outcome": "win",
                    },
                ],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "health": "-XS",
            },
        },
    ],
}
