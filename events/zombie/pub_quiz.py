# The Pub Quiz
# Your brain isn't what it used to be. The pub quiz is tonight.

EVENT = {
    "id": "zombie_pub_quiz",
    "forms": ["zombie"],
    "title": "The Pub Quiz",
    "description": (
        "Your old team wants you back for the pub quiz at The Wobbly Goose. You used to be their star.\n\nThese days your brain is as soft as porridge, and you've just spent ten minutes trying to remember the word for 'door'. The first question is about the capital of Peru."
    ),
    "options": [
        {
            "label": "Give it your best shot",
            "description": "It's in there somewhere.",
            "critical_success": "Something sparks in the porridge and you answer every question. Your team wins the meat raffle and a bottle of mystery spirits.",
            "success": "You get a surprising number right. The team comes third. Not bad for a dead person.",
            "mild_success": "You get two right. Your team is proud of you anyway, and buys you a packet of crisps.",
            "mild_failure": "You answer 'brains' to every question. Twice it's actually correct.",
            "failure": "You write 'door' on every answer sheet. You remembered the word, though.",
            "critical_failure": "You think so hard a bit of your brain falls out of your ear onto the answer sheet. The quizmaster disqualifies you for 'cheating'.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "Somewhere in your porridge brain is your degree. You pull out a surprising number of answers. The team comes third.",
                    "mild_failure": "You remember your graduation, the hat, and nothing that was on the course.",
                    "failure": "You write the title of your big university essay on every answer sheet. You remembered it, though.",
                    "critical_success": "Your whole education comes back at once, then leaves through your loose ear. The team wins first.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_stamp_society",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "There is a round about stamps. Your brain is porridge, but the porridge remembers the little holes round the edges.",
                },
            ],
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
        {
            "label": "Be the team's mascot",
            "description": "Sit there. Groan encouragingly.",
            "critical_success": "Your encouraging groans help the team to win. They name the team after you and buy you a hat.",
            "success": "The team loves having you there. You get lots of pats on the head.",
            "mild_success": "You groan at the right moments. Mostly. Once you groan during a minute's silence.",
            "mild_failure": "Your groaning puts off the team next door. They complain to the landlord.",
            "failure": "You fall asleep with your face in the bowl of peanuts.",
            "critical_failure": "You wake up mid-quiz and try to eat the quizmaster's microphone. The pub is cleared.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Cheat with a phone under the table",
            "conduct": "shifty",
            "description": "You can still sort of type.",
            "critical_success": "Your phone changes every answer to the right one, somehow. The team wins the big prize that has been building up for weeks.",
            "success": "You type slowly but correctly. The team wins. Nobody suspects the zombie.",
            "mild_success": "You get some answers, but your finger falls off on the screen and keeps typing by itself.",
            "mild_failure": "You type 'capital peru' and it phones your old maths teacher. Loudly. On speaker.",
            "failure": "The quizmaster catches you. Your whole team is banned from The Wobbly Goose.",
            "critical_failure": "You get caught, your team says they don't know you and the quizmaster reads your search history out loud. It's mostly 'how to reattach ear'.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-L"},
        },
        {
            "label": "Stay at home and read a book",
            "description": "Exercise your porridge brain.",
            "critical_success": "You read a whole encyclopaedia in one night and remember most of it. Your brain feels firmer than it has in months.",
            "success": "You read three chapters. You remember most of them. Progress.",
            "mild_success": "You read the same page forty times, but it's a really good page.",
            "mild_failure": "You fall asleep on the book and wake up with the words printed backwards on your face.",
            "failure": "You try to eat the book. It's a cookbook. It doesn't help.",
            "critical_failure": "You read a horror novel and scare yourself so badly that an eyeball pops out. You find it under the sofa a week later.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
    ],
}
