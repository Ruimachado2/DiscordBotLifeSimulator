# Person Versus Deckchair

EVENT = {
    "id": "sea_deckchair",
    "stages": ["adult", "senior"],
    "title": "Person Versus Deckchair",
    "description": (
        "The deckchair lies on the shingle in a heap of wood and stripes. "
        "A row of holidaymakers has turned their chairs, all perfectly assembled, to watch."
    ),
    "options": [
        {
            "label": "Trust your instincts",
            "description": "How hard can it be?",
            "critical_success": "One flick of the wrist and it stands. The audience gasps.",
            "success": "Up on the third try. You sit like royalty.",
            "mild_success": "It stands, at an angle. You sit at an angle.",
            "mild_failure": "It folds the moment you trust it.",
            "failure": "Your fingers are trapped and the beach enjoys every second.",
            "critical_failure": "You end up wearing it, and have to be cut out with help.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Study the joints first",
            "description": "It is a simple machine.",
            "critical_success": "You assemble it flawlessly and then run a short, popular clinic for others.",
            "success": "Theory meets practice. A sound chair.",
            "mild_success": "It takes until the sun goes in, but it stands.",
            "mild_failure": "You understand it completely and still cannot do it.",
            "failure": "You have built something, but not a chair.",
            "critical_failure": "It snaps and the attendant wants it made good.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sit on a towel",
            "description": "Admit nothing.",
            "critical_success": "Lying flat, you have the most restful afternoon of your year while others wrestle their chairs.",
            "success": "Comfortable enough. Nobody can collapse a towel.",
            "mild_success": "Lumpy, but peaceful.",
            "mild_failure": "Every stone is under you personally.",
            "failure": "The attendant charges you for the chair you are not using.",
            "critical_failure": "You doze off and wake up bright pink on one side only.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "health": "+S"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
