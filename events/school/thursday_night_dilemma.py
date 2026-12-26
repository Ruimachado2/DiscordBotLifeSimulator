# The Thursday Night Dilemma

EVENT = {
    "id": "first_party",
    "stages": ["teen"],
    "title": "The Thursday Night Dilemma",
    "description": (
        "It's Monday morning. Your friend Alex tells you there's "
        "a huge party on Thursday. Your crush will be there.\n\n"
        "There's just one problem: you have an important "
        "mathematics exam on Friday."
    ),
    "options": [
        {
            "label": "Study all week",
            "description": "Forget the party. Your future matters.",
            "critical_success": "You get full marks, the teacher writes 'genius?' on your paper, and your crush asks if you'll help them revise next time.",
            "success": "You study hard and ace the mathematics exam!",
            "mild_success": "You do well in the exam, but you can't stop wondering what happened at the party. Alex sends you forty photos.",
            "mild_failure": "You know most of the answers but muddle the last page. A middling grade, followed by a long list of party stories from Alex.",
            "failure": "You study all week, but the exam is much harder than expected.",
            "critical_failure": "You get the date wrong and turn up to the exam a day early. On Friday you sleep through your alarm and miss the real one.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "happiness": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "answer_key", "option": "use_the_answer_key"}]
                    },
                    "success": "No answer key this time, just you and the books. It turns out you can do it, and it feels better.",
                    "mild_success": "You pass honestly, which after last time feels like a new sport.",
                    "failure": "It's much harder without an answer key. You find yourself looking at the teacher's desk, and stop.",
                }
            ],
        },
        {
            "label": "Go to the party",
            "description": "You only live once!",
            "critical_success": "You dance, laugh and talk to your crush until the party ends. You swap numbers the next day and somehow scrape through the exam too.",
            "success": "You have an amazing night and get closer to your crush!",
            "mild_success": "You have a good time and talk to your crush, but spill a drink on their shoes. They laugh, mostly kindly.",
            "mild_failure": "You spend most of the party trapped in a conversation about bus timetables. You glimpse your crush across the room, just as they leave.",
            "failure": "The party is disappointing. You barely speak to your crush and regret not studying.",
            "critical_failure": "You fall into the paddling pool in front of everyone, crush included. You go home soaked, the photo goes round the school, and the exam goes badly.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "happiness": "+M", "intelligence": "-S", "stress": "+S"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Study and go to the party",
            "description": "Try to balance both.",
            "critical_success": "You revise in a quiet corner between dances. You get a great mark, and your crush thinks studying at a party is the coolest thing ever.",
            "success": "You manage to study and have an amazing time at the party!",
            "mild_success": "You manage both, sort of. You leave the party early to study and get a decent grade. Alex says you missed the best bit.",
            "mild_failure": "You bring your textbook to the party. Someone uses it as a coaster. You study a bit, party a bit, and do neither well.",
            "failure": "You don't study enough and arrive at the party exhausted.",
            "critical_failure": "You fall asleep at the party using your textbook as a pillow. Someone draws the quadratic formula on your face. It's the only maths you remember.",
            "checks": {"intelligence": 1, "social": 1, "stress": -1},
            "effects": {"intelligence": "+S", "social": "+S", "happiness": "+XS"},
        },
        {
            "label": "Stay home playing games",
            "description": "Exams and romance can wait.",
            "critical_success": "You find a game so good you finish it in one evening, sleep like a log and wake up oddly ready for the exam. Bliss.",
            "success": "You have a relaxing evening and discover a new favorite game.",
            "mild_success": "A lovely evening of games, though you lose every match to a ten-year-old online. Relaxing, but humbling.",
            "mild_failure": "You play until 3 a.m. and sleep through breakfast. The game was great. The exam, less so.",
            "failure": "You spend the entire week gaming and feel guilty about ignoring your responsibilities.",
            "critical_failure": "You game for four days straight, forget the exam exists and only remember when your parents find you asleep on the controller on Friday afternoon.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "intelligence": "-S", "stress": "-S"},
        },
    ],
}
