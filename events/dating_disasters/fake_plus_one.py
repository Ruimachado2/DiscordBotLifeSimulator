# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   date_great_aunt_dilys [dating_disasters/great_aunt_dilys.py]: hide_in_the_cloakroom, make_a_run_for_it on a win (in 6 to 15 days)
# --- End of story links ---

# The Fake Plus-One

EVENT = {
    "id": "date_fake_plus_one",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Fake Plus-One",
    "description": (
        "A stranger at the bus stop begs you to pretend to be their partner "
        "at their cousin's wedding. Just for one afternoon.\n\n"
        "By the time the soup arrives, the whole family thinks you're "
        "engaged, Great-Aunt Dilys has offered you her ring, and someone "
        "has asked you to give a speech."
    ),
    "options": [
        {
            "label": "Give the speech",
            "description": "Make it up. Make it moving.",
            "critical_success": "Your made-up love story makes the whole room cry, including the stranger, who realises it might be true. You start dating for real.",
            "success": "Everyone loves the speech. Afterwards, the stranger admits they had fun and asks you out properly. You start dating.",
            "mild_success": "The speech is a bit long, but people like it. The stranger laughs all the way home and suggests doing this again, without the lying.",
            "mild_failure": "You get the stranger's name wrong twice in the speech. Great-Aunt Dilys takes the ring back.",
            "failure": "You tell the story of how you met. It's the plot of a film everyone has seen. Everyone has seen it.",
            "critical_failure": "Mid-speech you accidentally reveal it's all fake. The bride faints. The groom asks for your number.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"social": "-M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Hit the dance floor",
            "description": "Dancing avoids awkward questions.",
            "critical_success": "You and the stranger dance until dawn and forget you were pretending. You start dating for real.",
            "success": "You dance brilliantly together. By the slow song, it doesn't feel fake. You start dating.",
            "mild_success": "You dance well enough. The stranger steps on your foot and apologises all night. It's sweet. A real date is agreed.",
            "mild_failure": "You do the conga into the wedding cake. It's a big cake. It falls slowly.",
            "failure": "Great-Uncle Bernard challenges you to a dance-off and wins. Everyone takes his side from then on.",
            "critical_failure": "You do a lift, drop the stranger into the chocolate fountain, and you're both thrown out wearing it.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S", "health": "-S"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Hide in the cloakroom",
            "description": "Wait among the coats until it's over.",
            "critical_success": "In the cloakroom you meet the bride's lovely cousin, who is also hiding. You chat all night among the coats.",
            "success": "A peaceful afternoon among the coats. You find five pounds in someone's pocket and leave it there, like a good person.",
            "mild_success": "Quiet and calm, apart from the coat attendant asking you every ten minutes if you're all right.",
            "mild_failure": "You fall asleep on the coats and wake up being driven home in the boot of a car with them.",
            "failure": "The family finds you and decides you're scared of getting married. They all come to talk you round among the coats.",
            "critical_failure": "The family thinks you've run off and calls the police. The wedding becomes a search party.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Make a run for it",
            "description": "There's a taxi outside. Probably.",
            "critical_success": "You run for it, the stranger leaps into the taxi with you, and you both laugh all the way to the chip shop.",
            "success": "You escape cleanly. The stranger texts later to say thanks, and that Dilys says hello.",
            "mild_success": "You get out, minus one shoe. Dilys sends it back in the post with a note: 'You'll always be family.'",
            "mild_failure": "The taxi is the wedding car. You end up at the honeymoon hotel.",
            "failure": "The whole family chases you across the car park, throwing confetti and shouting about the deposit.",
            "critical_failure": "You run, trip over a ribbon and are caught in the wedding photo mid-air. It's the one they frame.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
