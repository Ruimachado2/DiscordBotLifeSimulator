# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   college_pemberton_office_hour [college/pemberton_office_hour.py]: apologise_to_everyone, say_it_was_deliberate (in 3 to 9 days); send_a_recall on a loss (in 3 to 9 days)
# --- End of story links ---

# The Reply-All

EVENT = {
    "id": "college_reply_all_lecturer",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Reply-All",
    "description": (
        "You have just written a long, honest email about Dr Pemberton's lectures to a friend on your course. It calls him 'a sedative with a lanyard' (so dull he sends people to sleep). You pressed Reply All.\n\nThe email has gone to four hundred students. And Dr Pemberton."
    ),
    "options": [
        {
            "label": "Try to unsend it",
            "key": "send_a_recall",
            "description": "There's a button for this.",
            "critical_success": "It unsends from every account except Dr Pemberton's. He replies, 'A sedative with a lanyard? Fair.'",
            "success": "You unsend most of them, and only the keen students saw it.",
            "mild_success": "Half of them are unsent. The other half already laughed.",
            "mild_failure": "Everyone reads the next email. It says 'Message recalled', in bold.",
            "failure": "It doesn't unsend, and you now get four hundred replies saying 'recall failed'.",
            "critical_failure": "The unsend message goes to the wrong list. Now the whole university knows.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+XS"},
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Apologise to everyone",
            "conduct": "honest",
            "description": "Reply All, again.",
            "critical_success": "Your apology is so graceful that Dr Pemberton thanks you and offers to rewrite the lecture.",
            "success": "A warm apology goes down well. Dr Pemberton sends a kind, short reply.",
            "mild_success": "The apology is accepted, though some people say 'we liked the first email'.",
            "mild_failure": "You apologise and apologise again, and the thread grows to sixty messages.",
            "failure": "Your apology misspells his name. It is a different Dr Pemberton.",
            "critical_failure": "The apology is longer than the first email and has an attachment of your favourite photo.",
            "checks": {"social": 1},
            "effects": {"stress": "+S", "social": "+S"},
        },
        {
            "label": "Say it was deliberate",
            "description": "Make the most of the mess.",
            "critical_success": "The students agree. You are voted student leader for your course by a huge number and called a hero.",
            "success": "People respect the nerve. A few lecturers privately agree.",
            "mild_success": "People are impressed, but you get a stern meeting.",
            "mild_failure": "Dr Pemberton asks you to explain it. You can't.",
            "failure": "The department asks you to write two thousand words about what you learned.",
            "critical_failure": "Dr Pemberton makes the whole class read the email aloud. You read it, with feeling.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "stress": "+M"},
        },
        {
            "label": "Move to a new inbox",
            "description": "Start a new life. Change your email.",
            "critical_success": "Your new address is a fresh start, and the old one is forgotten within a day.",
            "success": "A new address and a clear conscience. You tell nobody.",
            "mild_success": "The new address works, but you've lost your old contacts.",
            "mild_failure": "You choose a silly new address, and it is just as embarrassing.",
            "failure": "Dr Pemberton emails the new address too. He had it already.",
            "critical_failure": "Your new address is one letter off from his, and you get his post for a term.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "-XS"},
        },
    ],
}
