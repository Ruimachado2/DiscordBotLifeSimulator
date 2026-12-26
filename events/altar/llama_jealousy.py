# Grizelda's favourite has been seen with a llama.

EVENT = {
    "id": "altar_llama_jealousy",
    "title": "Who Is the Llama?",
    "description": "A beige leaflet is nailed to Grizelda's altar, and the nail has been hammered in very hard. 'So,' says a voice like a disappointed headmistress. 'A llama.'",
    "weight": 3,
    "conditions": {
        "flags": ["goddess_favourite"],
        "rep": {
            "cult": {
                "min": 1,
            },
        },
    },
    "options": [
        {
            "label": "Say the llama means nothing to you",
            "description": "He can't hear you from here.",
            "critical_failure": "A llama walks past wearing your scarf. She has never been so offended.",
            "failure": "She asks about the robe you're still wearing.",
            "mild_failure": "She says 'hmm' and your tea is cold for a week.",
            "mild_success": "She accepts it, for now.",
            "success": "She's satisfied, and a little smug.",
            "critical_success": "She's so flattered that she gives the llama a cold, personally.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "rep": {
                    "cult": "-2",
                    "goddess": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "goddess": "-2",
                },
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Suggest there's room for two",
            "description": "You're a grown-up. So is she, probably.",
            "critical_failure": "She withdraws her favour with a slam you feel in your teeth.",
            "failure": "She goes very quiet and your shoelaces knot themselves.",
            "mild_failure": "She'll think about it. Thinking is loud.",
            "mild_success": "She allows the llama on Tuesdays.",
            "success": "She meets the llama, finds it unimpressive and stops worrying.",
            "critical_success": "Goddess and llama find they share several grudges. You're forgotten, happily.",
            "difficulty": "hard",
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
                    "goddess": "-3",
                },
            },
            "critical_failure_sets": {
                "flags": ["-goddess_favourite"],
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
    ],
}
