# Grandad's Jetpack

EVENT = {
    "id": "family_grandad_jetpack",
    "stages": ["teen", "young_adult"],
    "title": "Grandad's Jetpack",
    "description": (
        "Grandad has spent his retirement in the shed building a jetpack "
        "out of two fire extinguishers, a deckchair and a kettle. He says "
        "it's 'nearly ready'.\n\n"
        "He'd like a volunteer for the first flight. He'd do it himself, "
        "but his knees. You're the only one who didn't step backwards fast "
        "enough."
    ),
    "options": [
        {
            "label": "Strap in and fly",
            "description": "For Grandad. For science.",
            "critical_success": "You soar over the town like a superhero, land on the village green and are given the keys to the village. Grandad does a little jig.",
            "success": "You fly round the garden three times and land in the paddling pool. Grandad's never been prouder.",
            "mild_success": "You hover a metre off the ground for ten seconds. It's not much, but it's flight.",
            "mild_failure": "The jetpack goes sideways and takes you through the washing line.",
            "failure": "You fly straight up, then straight down, into the greenhouse.",
            "critical_failure": "The kettle boils over at two hundred feet and the deckchair folds up with you in it.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_leaf_blower_jetpack"]},
                    "critical_success": "You've flown a leaf blower. A kettle and a deckchair hold no fear. You loop the greenhouse and land in the chair you took off from.",
                    "success": "You've done this with a leaf blower. You fly round the garden three times and Grandad asks to see your technique again.",
                    "mild_failure": "Your leaf blower habits are wrong for a kettle. You clip the washing line.",
                    "failure": "You lean the way the leaf blower likes. The kettle disagrees. Greenhouse.",
                }
            ],
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Test-flew Grandad's jetpack. The kettle boiled at two hundred feet",
        },
        {
            "label": "Improve the design first",
            "description": "Maybe swap the kettle for something else.",
            "critical_success": "Your changes make it work perfectly. You and Grandad apply for a patent and a man from a university rings you both.",
            "success": "You add a parachute and a seat belt. Grandad says it's 'cheating', but lets you.",
            "mild_success": "You add cup holders. It doesn't fly any better, but the tea is safer.",
            "mild_failure": "You take something off and it turns out that was the bit that stopped it exploding.",
            "failure": "Your improvement sets the shed on fire. Grandad says it was due an upgrade anyway.",
            "critical_failure": "The jetpack takes off without anyone in it and is last seen heading for France. Grandad blames you.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "You add a parachute, a seat belt and some proper sums. Grandad says it's 'cheating', but lets you.",
                    "failure": "Your calculations are lovely. The shed is still on fire.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Suggest Grandad flies it",
            "description": "His invention, his glory.",
            "critical_success": "Grandad soars beautifully, does a loop and lands perfectly. He's on the local news and gets a lot of fan mail.",
            "success": "Grandad flies it to the end of the garden and back, shouting the whole way. Best day of his life.",
            "mild_success": "Grandad gets off the ground, briefly, then needs a sit down. Still counts.",
            "mild_failure": "Grandad's knees won't fit the straps. He's offended you even suggested it.",
            "failure": "Grandad takes off and lands in next door's pond. He's fine, but very damp and very cross with you.",
            "critical_failure": "Grandad flies off and doesn't come back until teatime, from Wales, in a taxi you have to pay for.",
            "money_lost": {"critical_failure": -130},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Tell Nan",
            "description": "She'll put a stop to it.",
            "critical_success": "Nan takes the jetpack, puts it in the loft and makes everyone a crumble. It's the nicest afternoon you've had in ages.",
            "success": "Nan confiscates the jetpack. Grandad grumbles, then admits he's relieved.",
            "mild_success": "Nan allows a test flight, but only for the cat. The cat isn't consulted.",
            "mild_failure": "Nan wants a go. Now nobody can stop her.",
            "failure": "Grandad finds out you told on him and builds a second jetpack, just to spite you.",
            "critical_failure": "Nan takes the jetpack and flies off to bingo. She doesn't come home for two days.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
    ],
}
