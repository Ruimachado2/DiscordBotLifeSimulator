# A frog tries to apologise to the witch.

EVENT = {
    "id": "frog_sorry_witch",
    "title": "Sorry, in Ribbits",
    "description": "{witch} has stopped by the pond with her shopping. This is your chance to say sorry. The only word you have is 'ribbit'.",
    "forms": ["frog"],
    "weight": 3,
    "conditions": {
        "cast": {
            "witch": "met",
        },
        "flags": ["-witch_powers"],
    },
    "options": [
        {
            "label": "Ribbit with real feeling",
            "description": "Put your whole throat into it.",
            "critical_failure": "In frog, that was something very rude, and she speaks frog.",
            "failure": "She mistakes it for complaining.",
            "mild_failure": "She says 'yes, dear' and walks on.",
            "mild_success": "She's touched, drops you a worm and turns you back. You've already eaten the worm.",
            "success": "She hears you out, sighs and turns you back.",
            "critical_success": "It's the finest apology she has ever had. She turns you back and lends you her cardigan.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "sets": {
                "form": "human",
                "cast": {
                    "witch": "+1",
                },
            },
            "critical_failure_sets": {
                "cast": {
                    "witch": "-2",
                },
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Spell it out in pondweed",
            "description": "Neatness counts.",
            "critical_failure": "A duck rearranges it into an insult.",
            "failure": "It floats apart before she looks.",
            "mild_failure": "She reads 'SORY' and corrects it with her stick.",
            "mild_success": "She reads it and nods.",
            "success": "She admires the lettering and forgives you a little.",
            "critical_success": "She photographs it for the allotment newsletter. You're forgiven.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "cast": {
                    "witch": "+1",
                },
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
