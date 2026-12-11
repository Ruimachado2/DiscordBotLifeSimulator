# Professional Mattress Tester

EVENT = {
    "id": "job_mattress_tester",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Professional Mattress Tester",
    "description": (
        "Snoozeworth Beds Ltd. has hired you as their new Senior Mattress "
        "Tester. Your job is to sleep. Professionally. In a shop window. "
        "While customers watch.\n\n"
        "On your first day, a clipboard-wielding supervisor named Nigel "
        "informs you that the last tester 'simply wasn't sleepy enough'."
    ),
    "options": [
        {
            "label": "Sleep with total commitment",
            "description": "Eight hours. Full pyjamas. Nightcap.",
            "success": (
                "You sleep so beautifully that a crowd gathers. Someone "
                "films it. 'Peaceful Window Sleeper' gets two million views "
                "and Nigel promotes you to Head of Naps."
            ),
            "failure": (
                "You snore so loudly the shop window cracks. Three customers "
                "flee, a dog howls in sympathy, and Nigel adds 'acoustic "
                "damage' to your performance review."
            ),
            "checks": {"health": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M", "stress": "-M"}
        },
        {
            "label": "Write brutally honest reviews",
            "description": "Every spring deserves your opinion.",
            "success": (
                "Your review of the 'Cloud Emperor 3000' ('like being hugged "
                "by a polite marshmallow') becomes the official slogan. You "
                "get a bonus."
            ),
            "failure": (
                "You describe the flagship model as 'a lasagne made of "
                "regret'. It is printed on every box by mistake. Sales "
                "collapse. Nigel weeps into his clipboard."
            ),
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "+XS"}
        },
        {
            "label": "Bounce on every bed",
            "description": "Quality control means vertical testing.",
            "success": (
                "You discover one mattress has the perfect bounce and invent "
                "a new sport on the spot. Children queue to watch. You are a "
                "local legend."
            ),
            "failure": (
                "You bounce off a king-size, through a display of pillows, "
                "and land in the bargain bin. You are now on sale for 40% off."
            ),
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+L", "health": "+S", "social": "+S"}
        },
        {
            "label": "Unionise the display beds",
            "description": "Workers' rights. Also, beds' rights.",
            "success": (
                "The other testers join you and you win longer naps and "
                "free hot cocoa. Nigel signs the agreement in his sleep."
            ),
            "failure": (
                "Nobody comes to the meeting because everyone fell asleep. "
                "Including you. Nigel finds you face-down on a bunk bed "
                "holding a protest sign that just says 'zzz'."
            ),
            "conditions": {"social": {"min": 50}},
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S", "money": "+XS"}
        }
    ]
}
