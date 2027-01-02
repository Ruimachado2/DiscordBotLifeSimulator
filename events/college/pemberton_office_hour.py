# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   college_reply_all_lecturer [college/reply_all_lecturer.py]: apologise_to_everyone, say_it_was_deliberate (in 3 to 9 days); send_a_recall on a loss (in 3 to 9 days)
# --- End of story links ---

# Dr Pemberton has not forgotten the reply-all.

EVENT = {
    "id": "college_pemberton_office_hour",
    "title": "Dr Pemberton Would Like a Word",
    "description": "Dr Pemberton's office door is open. He has printed your email. He has marked the words 'a sedative with a lanyard' (someone so dull they send people to sleep), covered the page in plastic and hung it from his name badge strap. 'Sit,' he says. 'I've been practising how I speak.'",
    "stages": ["young_adult"],
    "once": True,
    "after": [
        {
            "event": "college_reply_all_lecturer",
            "option": "apologise_to_everyone",
            "in_days": [3, 9],
        },
        {
            "event": "college_reply_all_lecturer",
            "option": "say_it_was_deliberate",
            "in_days": [3, 9],
        },
        {
            "event": "college_reply_all_lecturer",
            "option": "send_a_recall",
            "outcome": "loss",
            "in_days": [3, 9],
        },
    ],
    "options": [
        {
            "label": "Coach him",
            "description": "You started this.",
            "critical_success": "His next lecture gets a standing ovation. He credits you by name, and your marks have never looked so good.",
            "success": "You teach him to pause and to stop reading the slides. It helps. He's moved.",
            "mild_success": "He adds a joke. It's about tariffs.",
            "mild_failure": "He takes 'be livelier' to mean shouting.",
            "failure": "He practises on you for three hours.",
            "critical_failure": "He does a rap. In the lecture. Saying it was your idea.",
            "effects": {"social": "+M", "academics": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Say he's actually quite good",
            "conduct": "shifty",
            "description": "Lie beautifully.",
            "critical_success": "He's so touched that he offers to write you a reference of the kind usually reserved for saints.",
            "success": "He cheers up and takes the email off his badge strap.",
            "mild_success": "He half believes you.",
            "mild_failure": "He asks which lecture was your favourite. You name one he didn't give.",
            "failure": "He plays back a recording of you snoring in the front row.",
            "critical_failure": "He says that's going in an email, and copies in four hundred people.",
            "effects": {"stress": "-M", "academics": "+S"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Do the reading to say sorry",
            "key": "offer_to_do_the_reading_as_penance",
            "description": "All of it.",
            "critical_success": "You actually do it, and it turns out to be fascinating. Do not tell anyone.",
            "success": "Forty chapters later, you know things.",
            "mild_success": "You do the first five. He seems satisfied.",
            "mild_failure": "You read the wrong edition.",
            "failure": "You fall asleep on chapter two, in his chair.",
            "critical_failure": "You spill tea on his only copy of his own book.",
            "effects": {"academics": "+L", "happiness": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stick to what you said",
            "key": "stand_by_the_sedative_remark",
            "description": "Don't back down.",
            "critical_success": "He laughs until he has to lie down, and says nobody has been this honest with him in years. You get coffee with him every week.",
            "success": "He respects it. Grimly.",
            "mild_success": "He nods and writes something very small.",
            "mild_failure": "A long, long silence, at his usual slow speed.",
            "failure": "He assigns you to sit in the front row for the rest of the year.",
            "critical_failure": "He reports it, in a monotone, for ninety minutes, to a panel.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"academics": "-M"},
            "difficulty": "hard",
            "checks": {"social": 1},
        },
    ],
}
