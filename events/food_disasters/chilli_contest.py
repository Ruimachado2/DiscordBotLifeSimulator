# The Volcano Wing Challenge

EVENT = {
    "id": "food_chilli_contest",
    "title": "The Volcano Wing Challenge",
    "description": (
        "The local pub is holding its annual Volcano Wing Challenge. The "
        "sauce is so hot it is kept in a lead box and handled with tongs. "
        "Last year's champion can now see through time.\n\n"
        "Your friends have already put your name on the board."
    ),
    "options": [
        {
            "label": "Eat all twelve wings",
            "description": "Glory or the hospital. No in-between.",
            "success": "You finish all twelve without blinking. The pub falls silent. Your photo goes on the wall next to a fire extinguisher. Legend.",
            "failure": "After wing three you briefly leave your body and meet a talking chilli pepper who calls you weak. You wake up in the beer garden wrapped in a tablecloth.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L", "health": "-S"},
            "failure_effects": {"health": "-XL", "social": "-S"},
            "deadly": "Ate the hottest chilli wing in the world. The chilli won"
        },
        {
            "label": "Smuggle in a pint of milk",
            "description": "Hidden in your sleeve. Totally legal.",
            "success": "You sip discreetly between wings and finish a respectable second place. Nobody suspects a thing.",
            "failure": "The milk carton bursts mid-challenge, live on the pub's video stream. You are disqualified and now known locally as 'the Milk Bandit'.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"}
        },
        {
            "label": "Bribe the chef",
            "description": "A few notes for some mild wings.",
            "success": "The chef swaps your wings for barbecue ones. You win easily and feel only slightly guilty.",
            "failure": "The chef pockets your money and gives you a double dose. You set off the smoke alarm just by breathing out.",
            "conditions": {"money": {"min": 25}},
            "checks": {"money": 1, "social": 1},
            "effects": {"social": "+M", "stress": "-M", "money": "-S"}
        },
        {
            "label": "Become the commentator",
            "description": "Grab the mic. Narrate the suffering.",
            "success": "Your dramatic commentary is the highlight of the night. The pub hires you for next year.",
            "failure": "You get so excited you lick your fingers after touching the sauce bowl. You commentate the rest of the night in a high-pitched whisper.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M", "stress": "-XS"}
        }
    ]
}
