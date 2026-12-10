# The Parrot Will See You Now

EVENT = {
    "id": "job_parrot_interview",
    "min_age": 16,
    "max_age": 100,
    "title": "The Parrot Will See You Now",
    "description": (
        "You arrive for a job interview at Featherstone & Partners. The "
        "receptionist leads you into a boardroom where a large green "
        "parrot sits at the head of the table, wearing a tiny tie.\n\n"
        "'Mr Pickles will be conducting your interview,' she says, and "
        "leaves. The parrot stares at you. 'WHAT'S YOUR WEAKNESS?' it "
        "squawks."
    ),
    "options": [
        {
            "label": "Answer every question seriously",
            "description": "Treat Mr Pickles with full respect.",
            "success": (
                "You deliver a flawless answer about time management. Mr "
                "Pickles bobs his head approvingly and squawks 'HIRED! "
                "HIRED!' The HR department confirms this is legally binding."
            ),
            "failure": (
                "Halfway through your answer, Mr Pickles says 'BORING' "
                "eleven times, then eats your CV. HR reviews the footage "
                "and agrees with the parrot."
            ),
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": 10, "intelligence": 4, "happiness": 5}
        },
        {
            "label": "Squawk back at him",
            "description": "Speak his language. Fluently.",
            "success": (
                "You let out a magnificent squawk. Mr Pickles is "
                "astonished. You chat for an hour about seeds. You are "
                "hired as Senior Bird Liaison on double the salary."
            ),
            "failure": (
                "Your squawk is apparently a deeply rude word in parrot. "
                "Mr Pickles gasps, calls security, and security is "
                "another, much bigger parrot."
            ),
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": 12, "social": 6, "happiness": 6}
        },
        {
            "label": "Bribe him with a cracker",
            "description": "Every bird has a price.",
            "success": (
                "Mr Pickles accepts the cracker and stamps your application "
                "with his foot. You start Monday. You suspect this is how "
                "the CEO got hired too."
            ),
            "failure": (
                "Mr Pickles reports you to the ethics committee, which is "
                "three pigeons. You are banned from the building and the "
                "surrounding park."
            ),
            "checks": {"money": 1},
            "effects": {"money": 8, "stress": -5}
        },
        {
            "label": "Ask who's interviewing who",
            "description": "Flip it. Grill the parrot.",
            "success": (
                "Mr Pickles crumbles under your questioning and admits he "
                "doesn't know what the company does. Impressed, the board "
                "makes you his manager."
            ),
            "failure": (
                "Mr Pickles answers every question perfectly, including "
                "a detailed five-year business plan. You leave feeling "
                "deeply inadequate next to a bird."
            ),
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": 6, "happiness": 7, "money": 5}
        }
    ]
}
