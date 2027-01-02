# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_pub_quiz_spies [friends/after_friend_pub_quiz_spies.py]: buy_them_a_round on a win (in 2 to 8 days)
#   after_friend_pub_quiz_spies_badly [friends/after_friend_pub_quiz_spies_badly.py]: buy_them_a_round on a loss (in 2 to 8 days)
# --- End of story links ---

# The Pub Quiz Showdown

EVENT = {
    "id": "friend_pub_quiz_spies",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Pub Quiz Showdown",
    "description": (
        "Your pub quiz team has reached the final of the Tuesday league. "
        "Your opponents, 'The Retired Gentlemen', are four elderly men who "
        "are very obviously former spies.\n\n"
        "One of them is wearing a moustache over his moustache. The prize "
        "is a meat raffle and eternal glory."
    ),
    "options": [
        {
            "label": "Play it straight",
            "description": "You know things. Probably.",
            "critical_success": "You get every question right, including the picture round of old submarines. The Gentlemen salute you and vanish through a fire exit.",
            "success": "You win by a single point on a question about cheese. The meat raffle is yours.",
            "mild_success": "A draw. You share the meat raffle, which turns out to be one sausage, cut very carefully.",
            "mild_failure": "You lose by one point. One of the Gentlemen pats your head and says 'next time, kid'.",
            "failure": "The Gentlemen score 112 out of 50. Nobody is sure how. You come last behind the bar staff.",
            "critical_failure": "You answer 'Paris' to every question, including 'What's your team name?'. It's printed in the local paper.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M", "intelligence": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_stamp_society",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The final question is about the little holes round the edge of stamps. Nobody else in the building stands a chance.",
                    "failure": "The one stamp question of the night comes up and you blank. The Society will hear of this.",
                },
            ],
        },
        {
            "label": "Spy on the spies",
            "description": "Fight fire with fire. Wear a hat.",
            "critical_success": "You out-spy the spies, swap their answer sheet for a shopping list and win. They offer you a job you can't talk about.",
            "success": "You overhear their answers through a beer mat and a drinking straw. Victory, and only a little shame.",
            "mild_success": "You overhear half their answers. The other half are in code. You come second.",
            "mild_failure": "They spot you at once and feed you fake answers. 'The capital of Spain is Gerald.'",
            "failure": "They catch you, and one of them takes your photo for 'the files'. You hear clicking on your phone for weeks.",
            "critical_failure": "You fall through the pub's ceiling while crawling in the vents. The Gentlemen keep scoring on the way out.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "+S"},
            "failure_effects": {"health": -20, "stress": 20},
        },
        {
            "label": "Buy them a round",
            "description": "Old men love a free drink.",
            "critical_success": "The Gentlemen are so charmed they throw the final and tell you thrilling stories until closing time.",
            "success": "They warm right up and share their answers 'for old times' sake'. You win and they cheer.",
            "mild_success": "They drink the round and stay neutral. It's a fair fight, and a friendly one.",
            "mild_failure": "They accept the drinks and then destroy you anyway. 'Nothing personal,' says the double moustache.",
            "failure": "They have very expensive taste. Your round costs more than the meat raffle is worth, and they still win.",
            "critical_failure": "They order a bottle of something from 1961, make you pay for it and win anyway.",
            "checks": {"social": 1, "money": 1},
            "effects": {"social": "+L", "money": "-S"},
        },
        {
            "label": "Accuse them of being spies",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_pigeon_spoons",
                                "option": "take_your_cleanest_teaspoon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You lay a teaspoon on their table. All four go white, concede the quiz and leave by separate doors.",
                    "critical_success": "One of them sees the teaspoon, stands to attention and hands you the meat raffle unasked.",
                }
            ],
            "description": "Loudly, in front of everyone.",
            "critical_success": "They confess, take a bow and hand you the meat raffle out of respect. The whole pub stands to applaud.",
            "success": "They are disqualified for 'excessive mystery'. You win by default.",
            "mild_success": "The quizmaster takes five points off them for 'unfair moustaches'. You only just win.",
            "mild_failure": "They deny everything very convincingly. You're the one who looks suspicious now.",
            "failure": "The entire pub turns against you. The Gentlemen are much loved. You're banned on Tuesdays.",
            "critical_failure": "You wake up at home with no memory of the evening and a small paper umbrella in your pocket.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Call on your degree",
            "description": "You wrote an essay on this once.",
            "conditions": {"experiences": ["degree"]},
            "critical_success": "The final question is about the long essay you wrote at university. The oldest Gentleman takes off both moustaches to show respect and offers you 'a job abroad'.",
            "success": "Your degree wins you the round on drains in the Middle Ages, and the meat raffle with it.",
            "mild_success": "You remember about half of it, which is enough for a draw and half a raffle.",
            "mild_failure": "It turns out your degree was in the one subject that doesn't come up.",
            "failure": "You answer at great length and the quizmaster rules it out as 'showing off'.",
            "critical_failure": "One of the Gentlemen marked your dissertation. He reads out his comments.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
        },
    ],
}
