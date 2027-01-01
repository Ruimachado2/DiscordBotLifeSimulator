# The Pub Quiz Final

EVENT = {
    "id": "college_quiz_final",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Pub Quiz Final",
    "description": (
        "Your team, The Quizzly Bears, has reached the final of the student "
        "union pub quiz. Your opponents are the Professors, an actual team of "
        "professors who have won every year since 1981.\n\n"
        "The prize is a hundred pounds and a trophy that's just a bit of a "
        "lamp. The music round is next. Nobody on your team knows any music."
    ),
    "options": [
        {
            "label": "Play it straight",
            "conduct": "honest",
            "description": "Your best guesses. Honest answers.",
            "critical_success": "You beat the Professors by one point on a tie-breaker about otters. The union explodes with joy. The lamp is yours.",
            "success": "You win! The Professors shake your hands, stunned, and ask you to join them next year.",
            "mild_success": "A close second. The Professors buy you a round, which is a kind of victory.",
            "mild_failure": "You come third out of two teams. Nobody knows how.",
            "failure": "You get every music question wrong, including one about 'Happy Birthday'.",
            "critical_failure": "You write your team name wrong and are disqualified. The Professors win by default and don't even look up.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "academics": "+S", "happiness": "+M", "money": "+S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_cheese_society_treasurer",
                            },
                        ],
                    },
                    "success": "The final round is cheese. Having once been Treasurer of the Cheddar Appreciation Society, you sweep it. The Professors are stunned.",
                    "mild_success": "A cheese question saves you. Gary would be proud.",
                    "failure": "The one cheese question comes up and you, once a society Treasurer, say 'yellow'.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_lecture_hall_pigeon",
                                "option": "take_notes_next_to_it",
                            },
                        ],
                    },
                    "success": "The last question is about tariffs, and you sat next to a pigeon who took it very seriously. You win.",
                    "mild_success": "The pigeon's lecture on tariffs gets you half a point.",
                },
            ],
        },
        {
            "label": "Cheat with your phone in the loo",
            "conduct": "shifty",
            "description": "Look up the answers in the toilets.",
            "critical_success": "You get every answer right, nobody notices, and you win the whole rollover prize pot. You'll never be able to tell anyone how.",
            "success": "You win, and feel slightly dirty about it.",
            "mild_success": "You get some answers, but you were in the loo so long you missed the next round.",
            "mild_failure": "Your phone drops in the loo. Your answers are all slightly soggy.",
            "failure": "The quizmaster catches you. The Quizzly Bears are banned for life.",
            "critical_failure": "The Professors catch you and make you stand on a chair and say 'I am a cheat' into the microphone.",
            "checks": {"stress": -1},
            "difficulty": "hard",
            "critical_success_effects": {"money": 200},
            "effects": {"happiness": "+L", "money": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Make up fun wrong answers",
            "description": "If you can't win, make the quizmaster laugh.",
            "critical_success": "Your answers are so funny the quizmaster gives you a special prize, and someone puts them on the noticeboard.",
            "success": "You lose, but the whole room is laughing. You're the stars of the night.",
            "mild_success": "Some of your answers get a laugh. Some just get a long stare.",
            "mild_failure": "Nobody laughs. Not even your team. Especially not your team.",
            "failure": "The quizmaster reads out your rudest answer in front of your lecturer.",
            "critical_failure": "One of your joke answers turns out to be the right one. You win, and nobody believes you meant it.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Challenge the Professors to an arm wrestle instead",
            "description": "Change the game to one they can't win.",
            "critical_success": "You beat all four Professors. The union agrees this counts. The lamp is yours.",
            "success": "You win two out of three. The quiz is declared a draw.",
            "mild_success": "You beat the oldest one, who is ninety-two. Nobody is impressed.",
            "mild_failure": "The geology professor is incredibly strong. Rocks, you see.",
            "failure": "You lose to all four, and then to the quizmaster.",
            "critical_failure": "The physics professor uses leverage. Your arm goes a direction arms don't go.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Phone Clive for the cheese round",
            "description": "He did say any time.",
            "conditions": {"flags": ["clive_friend"]},
            "critical_success": "Clive answers on the first ring and stays on for all nine rounds. The Professors ask for his number.",
            "success": "Clive gets every cheese question and, unexpectedly, the one on opera. You win.",
            "mild_success": "Clive knows one answer and tells you about his week. It's enough for a draw.",
            "mild_failure": "Clive's phone goes to a very long message.",
            "failure": "The quizmaster hears Clive's voice from your pocket. Disqualified.",
            "critical_failure": "Clive joins the Professors. They had a better offer.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
