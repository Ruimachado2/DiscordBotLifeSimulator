# Very Small Shoes

EVENT = {
    "id": "rel_baby_shoes",
    "stages": ["young_adult", "adult"],
    "conditions": {
        "partner": ["dating", "married"],
        "children": {
            "max": 2,
        },
    },
    "max_age": 45,
    "weight": 3,
    "title": "Very Small Shoes",
    "description": "{partner} has come back from the charity shop with a pair of shoes no longer than your thumb. They've put them on the table and said nothing.",
    "options": [
        {
            "label": "Say yes to the shoes",
            "description": "Someone should fill them.",
            "critical_success": "A baby arrives in due course with feet exactly that size, and a lovely temper.",
            "success": "Within the year there's a baby, wearing the shoes on the wrong feet.",
            "mild_success": "There's a baby in due course, who kicks the shoes off hourly.",
            "mild_failure": "The shoes wait on the shelf. Not yet.",
            "failure": "It doesn't happen, and you both find the shoes hard to look at.",
            "critical_failure": "The shoes go missing, and the search turns into a row.",
            "sets": {
                "children": "+1",
            },
            "effects": {
                "happiness": "+L",
                "stress": "+M",
            },
            "checks": {
                "health": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Put them on the cat next door",
            "description": "Missing the point on purpose.",
            "critical_success": "The cat walks in them for a full minute. The footage is priceless.",
            "success": "A very silly afternoon.",
            "mild_success": "One shoe goes on.",
            "mild_failure": "The cat declines.",
            "failure": "The cat scratches you.",
            "critical_failure": "The cat leaves with the shoes and its owner wants a word.",
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "conduct": "shifty",
        },
        {
            "label": "Have the honest talk",
            "description": "Money, sleep and all.",
            "critical_success": "You end up with a plan, a budget and a warm glow.",
            "success": "A good, grown-up talk.",
            "mild_success": "You agree to talk again after payday.",
            "mild_failure": "You get as far as the word 'nursery'.",
            "failure": "You disagree about everything.",
            "critical_failure": "{partner} takes the shoes and goes to bed.",
            "effects": {
                "stress": "-M",
                "intelligence": "+XS",
            },
            "checks": {
                "social": 1,
            },
            "conduct": "honest",
        },
        {
            "label": "Return the shoes",
            "description": "Ask for the receipt.",
            "critical_success": "The shop refunds double by mistake and insists.",
            "success": "You get your money back, and {partner} shrugs.",
            "mild_success": "You get a voucher.",
            "mild_failure": "No refunds.",
            "failure": "{partner} buys them straight back.",
            "critical_failure": "The volunteer on the till tells the whole town why you returned them.",
            "effects": {
                "stress": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
                "success": "+XS",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
        },
    ],
}
