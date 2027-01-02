# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_future_interview [time_travel/after_time_future_interview.py]: bluff_confidently on a win (in 2 to 8 days)
#   after_time_future_interview_badly [time_travel/after_time_future_interview_badly.py]: bluff_confidently on a loss (in 2 to 8 days)
# --- End of story links ---

# The Job Interview From the Year 3000

EVENT = {
    "id": "time_future_interview",
    "stages": ["young_adult", "adult"],
    "weight": 0.6,
    "title": "The Job Interview From the Year 3000",
    "description": 'You turn up for a job interview and the interviewer floats in on a small cloud. She\'s from the year 3000, on a work placement, and the job doesn\'t exist yet.\n\n"So," she says. "Tell me about your experience with quantum filing and emotional lawnmowers."',
    "options": [
        {
            "label": "Bluff confidently",
            "conduct": "shifty",
            "description": "Nobody knows what those are anyway.",
            "critical_success": "You bluff so well she offers you a job as Head of Quantum Filing. The pay is in the future, but she pays a bonus now.",
            "success": "She's impressed. You don't get the job, it won't exist for 900 years, but you get a very nice reference and generous expenses.",
            "mild_success": "She seems half-convinced. She gives you a pen from the future that writes in every colour, plus expenses.",
            "mild_failure": "She asks a follow-up question. You panic and describe a normal lawnmower. She takes notes, worried.",
            "failure": "She knows you're making it all up and puts a note on your permanent record, which is very permanent.",
            "critical_failure": "Your bluff is so bad it creates a small paradox. You're now technically unemployable in four centuries.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "You mention your degree. 'A real one? From the olden days?' She doesn't give you the job, which won't exist for 900 years, but writes you a wonderful reference.",
                    "failure": "She looks up your degree in the archive of the year 3000 and finds your coursework.",
                }
            ],
        },
        {
            "label": "Ask what the job is",
            "description": "Honesty is the best policy.",
            "critical_success": "She explains, and you realise it's your dream job. She gives you a training manual from the future. You're 900 years ahead of everyone.",
            "success": "She explains, and you learn a lot about the future. Mostly about filing.",
            "mild_success": "She explains half of it before her cloud starts to drift off.",
            "mild_failure": "She explains, and none of it makes sense. You nod a lot.",
            "failure": "She explains, and the explanation gives you a headache that lasts a week.",
            "critical_failure": "She explains, and the knowledge is so far ahead of its time that your brain shuts down for a day to cope.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"intelligence": "+L"},
        },
        {
            "label": "Ask for a job in the year 3000",
            "description": "Fresh start. Very fresh.",
            "critical_success": "She takes you on a trial day in the year 3000. You're brilliant at it and come home with a pocketful of future money.",
            "success": "You spend a day in the year 3000. It's lovely. You come home with a souvenir and a good reference.",
            "mild_success": "You spend a day in the year 3000 and get very lost. Everybody is very polite about it.",
            "mild_failure": "You get to the year 3000 and find you've been booked for an emotional lawnmower shift. It cries the whole time.",
            "failure": "You come back to the present with a strange future cold that lasts a fortnight.",
            "critical_failure": "The year 3000 doesn't take you back. You have to take the long way home, through every Tuesday in between.",
            "checks": {"health": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Walk out",
            "description": "You don't need this kind of nonsense.",
            "critical_success": "You walk out and straight into a normal interview next door. You get that job instead, with a great salary.",
            "success": "You walk out feeling very sure of yourself. Good for you.",
            "mild_success": "You walk out and realise you've left your coat in the year 3000.",
            "mild_failure": "You walk out and the door leads into next week. You missed some things.",
            "failure": "You walk out and the interviewer follows you on her cloud, asking you to reconsider, all the way home.",
            "critical_failure": "You walk out and the door leads to a broom cupboard in 1653. It takes a while to sort out.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "critical_success_sets": {"flags": ["has_job"], "income": "+5"},
        },
        {
            "label": "Give the librarian as a reference",
            "description": "She did say you'd been helpful.",
            "conditions": {
                "happened": [
                    {
                        "event": "time_future_librarian",
                        "option": "offer_to_volunteer",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "The reference is so glowing she hires you on the spot for one afternoon, paid in advance, in today's money.",
            "success": "'You shelved for the Chrono-Library?' She stamps something and a small fee for your time appears in your pocket.",
            "mild_success": "The reference mentions your filing was 'adequate'. That is very high praise in 3000.",
            "mild_failure": "The reference is dated next year. She can't open it yet.",
            "failure": "The librarian mentions a creased page. The interview ends quite quickly.",
            "critical_failure": "The librarian arrives in person, shushing, and you are both asked to leave the century.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
