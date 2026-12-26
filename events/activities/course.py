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
            "description": "Free books, quiet tables, a librarian who sees all.",
            "critical_success": "You find a book that changes how you think about everything. The librarian gives you a nod of deep respect.",
            "success": "A long, quiet afternoon of reading. You leave with a head full of facts and a strong desire to share them.",
            "mild_success": "You learn quite a lot, mostly about the man at the next table who reads with his lips moving.",
            "mild_failure": "You fall asleep on a book about the Romans and wake up with Latin printed backwards on your cheek.",
            "failure": "You spend three hours reading the same paragraph. You still don't know what it said. It was about cheese.",
            "critical_failure": "You knock over an entire bookshelf, which knocks over the next one. The librarian's silence is the loudest thing you've ever heard.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "academics": "+S", "stress": "-XS"},
        },
    ],
}
