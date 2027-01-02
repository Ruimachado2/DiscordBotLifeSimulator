# The llama doesn't recognise Lintwold.

EVENT = {
    "id": "lintwold_llama_offended",
    "title": "The Llama Is Offended",
    "description": "A llama's head is peering through a gap between two coats. It looks at Lintwold, then at you. It has clearly never been consulted about this place.",
    "place": "lintwold",
    "faction": "cult",
    "weight": 2,
    "conditions": {
        "rep": {
            "cult": {
                "min": 4,
            },
        },
    },
    "options": [
        {
            "label": "Explain Lintwold to it",
            "description": "Start with the coats.",
            "critical_failure": "It spits on the explanation and on you.",
            "failure": "It takes the whole thing personally.",
            "mild_failure": "It stops listening at 'mothball'.",
            "mild_success": "It accepts that somewhere else exists.",
            "success": "It blesses one button, though it doesn't really want to.",
            "critical_success": "It's so taken with the place that it claims it. The cult will hear you helped.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "rep": {
                    "cult": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "cult": "-1",
                },
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Pretend you can't see it",
            "description": "Admire a sleeve.",
            "critical_failure": "It follows you, humming, for a week of no time at all.",
            "failure": "It knows you can see it.",
            "mild_failure": "You admire the sleeve for too long.",
            "mild_success": "It pulls its head back, in a huff.",
            "success": "It decides it was never here either.",
            "critical_success": "You ignore it perfectly. Even the llama is impressed.",
            "checks": {
                "social": 1,
            },
            "failure_sets": {
                "rep": {
                    "cult": "-1",
                },
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
