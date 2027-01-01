# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_job_parrot_interview [weird_jobs/after_job_parrot_interview.py]: squawk_back_at_him on a win (in 2 to 8 days)
# --- End of story links ---

# The Parrot Will See You Now

EVENT = {
    "id": "job_parrot_interview",
    "title": "The Parrot Will See You Now",
    "description": (
        "You arrive to be interviewed for a day's temping at Featherstone & Partners. The "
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
            "critical_success": "Your answers are so good that Mr Pickles gives you the corner office and a share of the sunflower seed budget until five o'clock. HR stamps it immediately.",
            "success": (
                "You deliver a flawless answer about time management. Mr "
                "Pickles bobs his head approvingly and squawks 'HIRED! "
                "HIRED!' The HR department confirms this is legally binding until five o'clock."
            ),
            "mild_success": "Mr Pickles squawks 'HIRED', then 'MAYBE', then 'CRACKER'. HR decides you're hired until lunch, which is still a job.",
            "mild_failure": "Mr Pickles listens politely, then falls asleep on the perch. HR says that's not a no, just not a yes. They'll call you. They won't.",
            "failure": (
                "Halfway through your answer, Mr Pickles says 'BORING' "
                "eleven times, then eats your CV. HR reviews the footage "
                "and agrees with the parrot."
            ),
            "critical_failure": "Mr Pickles takes offence at your firm handshake and bites your finger, then your tie, then your CV, page by page, keeping eye contact throughout.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+S", "intelligence": "+S", "happiness": "+S"},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Squawk back at him",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "job_duck_crossing_guard",
                                "option": "quack_at_the_ducks",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your fluent Duck gives your squawk a lovely accent. Mr Pickles is charmed, and hires you for the day.",
                    "mild_success": "Mr Pickles says your squawk has 'a touch of pond' about it, but hires you until lunch.",
                    "failure": "You slip into Duck halfway through. Mr Pickles has strong views on ducks. Security is called.",
                }
            ],
            "description": "Speak his language. Fluently.",
            "critical_success": "Your squawk is so eloquent that Mr Pickles weeps. You're made Head of Bird Relations for the day, with your own perch in the boardroom.",
            "success": (
                "You let out a magnificent squawk. Mr Pickles is "
                "astonished. You chat for an hour about seeds. You are "
                "hired for the afternoon as Senior Bird Liaison, at double the rate."
            ),
            "mild_success": "Your squawk impresses Mr Pickles, who hires you on the spot, but only as a translator, for one meeting, paid partly in seeds.",
            "mild_failure": "Your squawk is fine, but your parrot accent is so regional that Mr Pickles laughs for ten minutes. You leave without the job, to more laughter.",
            "failure": (
                "Your squawk is apparently a deeply rude word in parrot. "
                "Mr Pickles gasps, calls security, and security is "
                "another, much bigger parrot."
            ),
            "critical_failure": "Your squawk accidentally declares war on all parrots. Flocks follow you home for a month. Someone leaves a single feather on your pillow.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+S", "social": "+M", "happiness": "+M"},
        },
        {
            "label": "Bribe him with a cracker",
            "description": "Every bird has a price.",
            "critical_success": "Mr Pickles loves the cracker so much you're made Head of Snacks for the day. The whole board eats out of your hand. Literally.",
            "success": (
                "Mr Pickles accepts the cracker and stamps your application "
                "with his foot. You start at once and finish at five. You suspect this is how "
                "the CEO got hired too."
            ),
            "mild_success": "Mr Pickles takes the cracker and hires you for the day, but now expects one every hour, warmed, on a tiny plate.",
            "mild_failure": "Mr Pickles takes the cracker, eats it slowly, then squawks 'NEXT CANDIDATE'. You've been played by a parrot.",
            "failure": (
                "Mr Pickles reports you to the ethics committee, which is "
                "three pigeons. You are banned from the building and the "
                "surrounding park."
            ),
            "critical_failure": "The cracker is the wrong brand. Mr Pickles throws it at you, then throws a tantrum, then has security carry you out in a large birdcage.",
            "checks": {"money": 1},
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Ask who's interviewing who",
            "description": "Flip it. Grill the parrot.",
            "critical_success": "Mr Pickles confesses everything, resigns and flies out of the window. The board makes you chief executive until five o'clock. The tiny tie is yours.",
            "success": (
                "Mr Pickles crumbles under your questioning and admits he "
                "doesn't know what the company does. Impressed, the board "
                "makes you his manager for the rest of the day."
            ),
            "mild_success": "You win the argument, but Mr Pickles stays on as your line manager for the day. Every meeting ends with someone shouting 'CRACKER'.",
            "mild_failure": "Mr Pickles answers every question with a question. You go round in circles for an hour and leave with a headache and no job.",
            "failure": (
                "Mr Pickles answers every question perfectly, including "
                "a detailed five-year business plan. You leave feeling "
                "deeply inadequate next to a bird."
            ),
            "critical_failure": "Mr Pickles asks where you see yourself in five years. You say 'not here'. The parrot nods slowly and has you removed from the building.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "happiness": "+M", "money": "+XS"},
        },
        {
            "label": "Tell him about your travels",
            "description": "He's from somewhere warm. Allegedly.",
            "critical_success": "You describe a jungle you once saw from a coach. Mr Pickles weeps, makes you a partner until teatime and asks you to take him next time.",
            "success": "Mr Pickles listens, rapt, to every hostel story. You are hired as Head of Abroad, today only.",
            "mild_success": "He enjoys the first hour. You are hired for the afternoon, to tell the rest.",
            "mild_failure": "He asks to see the photos, and there are only ones of your thumb.",
            "failure": "It turns out he's been to all of those places, business class. He is not impressed.",
            "critical_failure": "You imitate a local parrot you met on holiday. It was a relative. Security is called.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "money": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "experiences": [
                    "travelled",
                ],
            },
        },
    ],
}
