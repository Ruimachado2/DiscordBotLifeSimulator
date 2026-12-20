# The Big Interview

EVENT = {
    "id": "job_interview",
    "stages": ["young_adult", "adult"],
    "conditions": {"income": {"max": 9}},
    "title": "The Big Interview",
    "description": (
        "You've landed an interview for a job you really want: better "
        "pay, nice office, interesting work. Tomorrow at 9 a.m. you'll "
        "sit across from three senior managers.\n\n"
        "How do you prepare?"
    ),
    "options": [
        {
            "label": "Prepare thoroughly",
            "description": "Research the company and rehearse your answers.",
            "critical_success": "You prepared for every question and three they forgot to ask. They offer you the job before the interview is over.",
            "success": "You answer every question perfectly and get the job!",
            "mild_success": "You get the job, but you over-rehearsed and recite your answers like a robot. The panel is slightly frightened of you.",
            "mild_failure": "You know every answer, but freeze on your own name. They say they'll be in touch. They won't.",
            "failure": "They ask nothing you prepared for and you stumble through it.",
            "critical_failure": "You prepared for the wrong company. You spend twenty minutes praising their bakery range. They sell insurance.",
            "checks": {"intelligence": 1, "academics": 1, "stress": -1},
            "effects": {"intelligence": "+XS", "stress": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"income": 10},
        },
        {
            "label": "Wing it with charm",
            "description": "People hire people they like.",
            "critical_success": "The panel laughs so hard they cancel the other interviews. You get the job and an invitation to the Christmas party, already.",
            "success": "You have the panel laughing within minutes. The job is yours.",
            "mild_success": "Your charm gets you the job, but one of the panel never laughed once, and is now your manager.",
            "mild_failure": "One manager laughs, two don't. You're told you were 'a lot of fun' and that they've gone with someone else.",
            "failure": "Your jokes fall flat and they look at you like you're lost.",
            "critical_failure": "You open with a joke about the boss's haircut. The boss is on the panel, with the haircut. You show yourself out.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "failure_effects": {"happiness": "-S", "social": "-XS"},
            "sets": {"income": 9},
        },
        {
            "label": "Exaggerate your CV",
            "description": "Everyone does it, right?",
            "critical_success": "Nobody checks, and the skill you made up turns out to be something you're naturally good at. You get the job and a title with 'Head' in it.",
            "success": "Nobody checks. You get the job, and a bigger title than you expected.",
            "mild_success": "You get the job, but they noticed the bit about speaking Portuguese. Your first meeting is in Lisbon. You buy a phrasebook.",
            "mild_failure": "They spot one fib, the black belt in karate, and politely don't mention it. They also don't offer you the job.",
            "failure": "They ask you to demonstrate a skill you made up. Silence.",
            "critical_failure": "Your made-up referee turns out to be the interviewer's own parent, who has never heard of you and rings in during the interview to say so.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+XS", "stress": "+M"},
            "failure_effects": {"social": "-M"},
            "sets": {"income": 12},
        },
        {
            "label": "Negotiate a higher salary",
            "description": "Know your worth and ask for it.",
            "critical_success": "They meet your number, add a company car and give you your birthday off. You have never felt so expensive.",
            "success": "They meet your number. You'll earn far more than you hoped!",
            "mild_success": "They meet your number, but your new office is the old stationery cupboard. It's a nice cupboard.",
            "mild_failure": "They pause, breathe in slowly and say they'll 'think about it'. The job goes to someone who asked for less.",
            "failure": "They think you're arrogant and offer the job to someone else.",
            "critical_failure": "You name a number. They laugh. You panic and name a bigger one. Security shows you out, still laughing.",
            "conditions": {"intelligence": {"min": 55}},
            "checks": {"intelligence": 1, "academics": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "+S"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"income": 14},
        },
    ],
}
