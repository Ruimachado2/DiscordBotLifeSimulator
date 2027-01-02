# The Forgotten Lanyard

EVENT = {
    "id": "work_forgotten_lanyard",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Forgotten Lanyard",
    "description": (
        "You have left your security pass at home, and the turnstile at work has gone red. "
        "Behind the glass, a guard named Keith looks at you as though you have asked for a loan.\n\n"
        "You work here. Keith has said hello to you every single day."
    ),
    "options": [
        {
            "label": "Plead with Keith",
            "description": "You always say good morning to him.",
            "critical_success": "Keith waves you in, gives you a visitor badge with a funny photo and calls you 'a good one'.",
            "success": "Keith sighs, signs you in and tells you to be careful. You are very grateful.",
            "mild_success": "Keith lets you in, but makes you wear a sticker that says VISITOR.",
            "mild_failure": "Keith asks three questions about your mother's maiden name.",
            "failure": "Keith has never seen you before, he says, and he will need to check this with someone.",
            "critical_failure": "Keith has been replaced by a man called Gavin, who has never met you and will not change his mind.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Sneak in behind someone",
            "key": "tailgate_someone_in",
            "description": "Hurry in close behind them.",
            "critical_success": "You slip through as if you owned the place and nobody even blinks.",
            "success": "You are in, and your heart beats a bit faster than usual.",
            "mild_success": "You get in, though the person in front gives you a long look.",
            "mild_failure": "The turnstile catches you in the middle and you do a sort of dance.",
            "failure": "The alarm sounds and the whole lobby turns to see you wedged in place.",
            "critical_failure": "You sneak in behind your own boss, who thinks you are a very odd burglar.",
            "checks": {"fitness": 1, "stress": 1},
            "effects": {"stress": "+S", "fitness": "+S"},
        },
        {
            "label": "Go home and get it",
            "description": "A long, slow walk for a piece of plastic.",
            "critical_success": "The walk clears your head, you find a pound on the way, and you come back feeling like a winner.",
            "success": "It takes an hour but you are in, a bit sweaty and with a clear conscience.",
            "mild_success": "You get your pass, miss a meeting and feel only a little guilty.",
            "mild_failure": "You get home to find the pass is still not there, and then find it in your coat.",
            "failure": "The bus is late both ways and you miss most of the day.",
            "critical_failure": "You find the lanyard, lose it on the bus and have to go back for the third time.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "money": "-S"},
            "money_gained": {"critical_success": 1},
        },
        {
            "label": "Wait in the lobby for a friend",
            "description": "Someone you know will be along soon.",
            "critical_success": "Three friends arrive, one with a spare pass and one with coffee.",
            "success": "A colleague spots you, scans you in and buys you a coffee for the trouble.",
            "mild_success": "It takes half an hour, but you do get in and chat to a nice plant.",
            "mild_failure": "Everyone who arrives is somebody you have never really liked.",
            "failure": "You wait in a comfy chair for an hour, and then fall asleep.",
            "critical_failure": "You wait so long that a delivery man hands you a parcel and leaves, and now you are in charge of it.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "+S"},
        },
        {
            "label": "Try the Floor 13 pass",
            "description": "It was in your other pocket.",
            "critical_success": "The turnstile bows. Keith salutes. You are waved through for the rest of your life, and the canteen lady calls you 'your eminence'.",
            "success": "Green light. Keith reads the pass, decides he didn't, and lets you in.",
            "mild_success": "It works, but it takes you in by way of a corridor you've never seen.",
            "mild_failure": "The turnstile thinks about it for twenty minutes.",
            "failure": "The pass only opens one door, and it's upstairs. You miss your morning.",
            "critical_failure": "Keith presses a button under the desk and a very quiet person arrives to ask where you got it.",
            "conditions": {
                "happened": [{"event": "work_floor_thirteen", "option": "press_the_button"}]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
