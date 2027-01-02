# The Ringer

EVENT = {
    "id": "alien_pub_quiz_ringer",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.5,
    "title": "The Secret Expert",
    "description": "A tall, quiet stranger in a beige anorak has joined your pub quiz team. He answers every question instantly, but gets the 'name three fruits' round wrong. His answers were 'Glorb', 'Plenk' and 'Tuesday'.\n\nThe quizmaster is giving you a long look.",
    "options": [
        {
            "label": "Let him play",
            "description": "He's very good at geography. Eventually.",
            "critical_success": "He wins the team the meat prize draw, the quiz and a ban from all quizzes for life. You've never been prouder.",
            "success": "He knows every capital city and several you've never heard of. You win free drinks and he leaves a tip in money nobody recognises.",
            "mild_success": "You come second. He sulks about the answer to question seven, which he says was 'unfair to everyone'.",
            "mild_failure": "He confidently answers every music question by making the screechy noise of an old computer. You get zero points.",
            "failure": "Plenk is not a fruit. The quizmaster disqualifies the team and the stranger takes it personally.",
            "critical_failure": "The stranger corrects the quizmaster on the date of an event that hasn't happened yet. The pub goes quiet and you are all asked to leave.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "+S"},
        },
        {
            "label": "Coach him on fruit",
            "description": "Apples. Pears. Bananas. Easy.",
            "critical_success": "By the end of the night he can name forty fruits and has fallen in love with the satsuma. He says his name is Keith and you are now best friends.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Keith"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "By the end of the night he can name forty fruits and has fallen in love with the satsuma. He names it after you.",
                }
            ],
            "success": "He gets the hang of fruit and keeps a pear in his pocket for later. The team is delighted.",
            "mild_success": "He learns 'banana' and uses it for everything. It's a start.",
            "mild_failure": "He nods solemnly and writes 'Fruit' for every answer. Technically correct. No points.",
            "failure": "He eats the beer mat to understand fruit better. You spend the evening reassuring the landlord.",
            "critical_failure": "He decides lemons are the enemy and challenges the bar's entire stock to a duel. You pay for the damage.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"social": "+M", "stress": "+XS"},
        },
        {
            "label": "Quietly ask where he's from",
            "description": "Nicely. Casually. Between rounds.",
            "critical_success": "He tells you everything, in a whisper, then buys the round. It's the best conversation you've had all year.",
            "success": "He says 'Not far, but sideways' and smiles. It is the most honest answer you've ever had at a quiz.",
            "mild_success": "He says 'Stockport' with suspicious speed. You decide to believe him.",
            "mild_failure": "He answers with a long number and looks sad. You decide not to ask again.",
            "failure": "He is upset and spends the night staring angrily at you over the crisps.",
            "critical_failure": "He hears 'where are you from' as 'where are you going' and leaves mid-round, taking your coat and the team pen.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_exchange_student",
                                "outcome": "win",
                            }
                        ],
                        "not_happened": [
                            {
                                "event": "alien_exchange_student",
                                "option": "keep_out_of_glorp_s_way",
                            }
                        ],
                    },
                    "success": "He says 'Not far, but sideways. Glorp says you were a good host.' It is the nicest thing anyone has said at a quiz.",
                    "mild_success": "He says Glorp mentioned you, then goes very quiet about the rest.",
                    "failure": "'Glorp said you'd be nosy,' he says, and turns his back for the whole music round.",
                }
            ],
        },
        {
            "label": "Report him to the quizmaster",
            "conduct": "honest",
            "description": "Cheating is cheating.",
            "critical_success": "The quizmaster thanks you, gives you the free pie and quietly confiscates the stranger's tiny glowing earpiece.",
            "success": "The stranger is asked to move to the other team, who are so bad they don't notice his answers.",
            "mild_success": "The quizmaster shrugs, says 'rules are rules' and does nothing at all.",
            "mild_failure": "The quizmaster agrees, then lets the stranger stay when he offers him a small humming stone.",
            "failure": "Nobody believes you and the team calls you a sore loser. The stranger waves kindly.",
            "critical_failure": "You are banned for blaming him falsely. The stranger takes your seat and your pie.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
