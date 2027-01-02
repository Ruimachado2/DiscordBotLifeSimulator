# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   course_exam [college/course_exam.py]: sign_up_for_an_evening_course on a win (in 4 days)
# --- End of story links ---

# Learning something new (an activity: players pick it with /activity)

EVENT = {
    "id": "activity_course",
    # An activity: never the day's event, its options are picked with /activity.
    "activity": True,
    "title": "Learning Something New",
    "description": "Your brain has been asking for a challenge. Or a nap. Hard to tell.",
    "options": [
        {
            "label": "Sign up for an evening course",
            "description": "Pottery, Spanish, coding: there's an exam at the end.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_dragon_courtesy_call",
                                "outcome": "win",
                                "option": "ask_him_about_the_tax_rules",
                            },
                        ],
                    },
                    "success": "After a dragon on tax rules, an evening class feels like a holiday. You love it, and the exam is in a few days.",
                },
            ],
            "critical_success": "You turn out to be a natural. The tutor uses your work as the example, and the exam is in a few days.",
            "success": "You sign up, buy a very serious notebook and love the first class. The exam is in a few days.",
            "mild_success": "The course is great, but you sit next to someone who answers every question before it's asked. The exam is in a few days.",
            "mild_failure": "You turn up to the wrong room and spend an evening in Advanced Bellringing. Too embarrassed to go back, you quietly drop out.",
            "failure": "You pay, then realise the course is in a language you don't speak. Which is the language it's teaching. You drop out.",
            "critical_failure": "You set fire to the pottery wheel on day one. Nobody knew that was possible. You are politely asked not to come back.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "stress": "+S", "intelligence": "+M", "academics": "+M"},
            "failure_effects": {"happiness": "-S"},
            "followup": {"event": "course_exam", "in_days": 4},
        },
        {
            "label": "Study at the library",
            "sets": {"flags": ["mood_inspired"]},
            "description": "Free books, quiet tables, a librarian who sees everything.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_librarian_truce",
                                "outcome": "win",
                                "option": "offer_to_volunteer_instead",
                            },
                        ],
                    },
                    "success": "The staff remember your work with the book trolley and give you the good chair. You leave with a head full of facts.",
                    "failure": "You read the same paragraph for three hours. A librarian you once worked beside brings you a bookmark.",
                },
            ],
            "critical_success": "You find a book that changes how you think about everything. The librarian gives you a nod of deep respect.",
            "success": "A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.",
            "mild_success": "You learn quite a lot, mostly about the man at the next table who reads with his lips moving.",
            "mild_failure": "You fall asleep on a book about the Romans and wake up with Latin printed backwards on your cheek.",
            "failure": "You spend three hours reading the same paragraph. You still don't know what it said. It was about cheese.",
            "critical_failure": "You knock over an entire bookshelf, which knocks over the next one. The librarian's silence is the loudest thing you've ever heard.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "academics": "+S", "stress": "-XS"},
        },
        {
            "label": "Ask Mrs Quill for a reading list",
            "description": "Quietly. She'll have one ready.",
            "conditions": {
                "cast": {
                    "librarian": {
                        "min": 1,
                    },
                },
                "flags": [
                    "-wanted_librarians",
                ],
                "not_happened": [
                    {
                        "event": "ambush_librarians",
                        "option": "turn_the_head_librarian_into_a_frog",
                        "outcome": "win",
                    },
                ],
            },
            "critical_success": "The list is so exactly right that you read all night and wake up cleverer. She laminates your name.",
            "success": "Six books, each better than the last. You've rarely learnt so much.",
            "mild_success": "You get through two of them.",
            "mild_failure": "The first one is about bookmarks.",
            "failure": "The list is in her shorthand.",
            "critical_failure": "The books are all about returning things on time. It feels pointed.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "academics": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "cast": {
                    "librarian": "+1",
                },
                "flags": [
                    "mood_inspired",
                ],
            },
        },
    ],
}
