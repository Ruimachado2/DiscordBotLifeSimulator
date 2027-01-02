# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_sport_parents_race [sports_and_competitions/after_sport_parents_race.py]: run_it_properly on a win (in 2 to 8 days)
#   after_sport_parents_race_badly [sports_and_competitions/after_sport_parents_race_badly.py]: run_it_properly on a loss (in 2 to 8 days)
# --- End of story links ---

# The Parents' Race

EVENT = {
    "id": "sport_parents_race",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Parents' Race",
    "description": (
        "It is sports day at the primary school, and the headteacher has suddenly announced a parents' race, and says any grown-up will do. You were only here for the cake.\n\nA man in proper running shoes is stretching next to you. He is doing lunges. He has a stopwatch."
    ),
    "options": [
        {
            "label": "Run it properly",
            "description": "Sprint. Elbows out.",
            "critical_success": "You cross the line first by a full body length. The children chant your name and the man with the stopwatch asks if you have ever considered coaching.",
            "success": "You only just win, by a nose, a shoe and a bit of pride. You are given a sticker and a very small medal.",
            "mild_success": "You come third and nobody is injured. You are given a sticker that says 'Well Done Grown-Up'.",
            "mild_failure": "You pull a muscle in the first ten metres and finish the race limping and smiling.",
            "failure": "Your shoelace comes undone at full speed. You finish last, on your hands, to a round of polite clapping.",
            "critical_failure": "You trip over the egg-and-spoon lane and flatten the whole reception class's eggs. A very small child gives you a very long stare.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "health": "-XS", "fitness": "+XS"},
        },
        {
            "label": "Jog at the back",
            "description": "Taking part is what counts.",
            "critical_success": "You and the last runner cross the line hand in hand. The school photographer catches it and it goes in the school booklet.",
            "success": "You finish last, and the cheering is so kind that you almost enjoy it.",
            "mild_success": "You finish near the back, with a pain in your side, a smile and a free piece of orange.",
            "mild_failure": "You jog so slowly that the egg-and-spoon children overtake you on the way back.",
            "failure": "A grandmother overtakes you on the final bend and does not look back.",
            "critical_failure": "You stop to tie your shoe, and the sports day moves on to the next event without you. Nobody comes to find you for twenty minutes.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-XS"},
        },
        {
            "label": "Trip the man with the stopwatch",
            "description": "Purely by accident, you understand.",
            "text_variants": [
                {
                    "conditions": {"children": {"max": 0}},
                    "failure": "He stays up, you go down, and a child you have never seen before shouts 'that's not anybody's parent' at the top of their voice.",
                }
            ],
            "critical_success": "He goes down in a graceful roll, you run on to victory, and the parents agree he deserved it.",
            "success": "He stumbles, you win, and he mutters about 'sportsmanship' for the rest of the afternoon.",
            "mild_success": "He wobbles but stays upright. You still beat him, mostly out of nerves.",
            "mild_failure": "You mean to trip him but trip yourself. He steps over you with a polite nod.",
            "failure": "He stays up, you go down, and somebody else's child asks loudly who you even belong to.",
            "critical_failure": "He falls, you fall, and the pair of you take out the finishing tape and the headteacher. You are both disqualified.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+M", "social": "-S"},
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Stay on the picnic blanket",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "sport_pancake_race", "option": "run_flat_out"}]
                    },
                    "success": "You ran with a frying pan. You have done your bit. You eat sponge in peace.",
                    "mild_success": "Somebody remembers you from the pancake race and tries to get you up. You point at the cake.",
                    "failure": "Somebody shouts that you did the pancake race, so surely you'll run. A dog finishes your sponge while you argue.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "sport_pancake_race", "option": "jog_and_flip_with_care"}
                        ]
                    },
                    "success": "You ran with a frying pan. You have done your bit. You eat sponge in peace.",
                    "mild_success": "Somebody remembers you from the pancake race and tries to get you up. You point at the cake.",
                    "failure": "Somebody shouts that you did the pancake race, so surely you'll run. A dog finishes your sponge while you argue.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_pancake_race",
                                "option": "bring_your_own_sugar_and_lemon",
                            }
                        ]
                    },
                    "success": "You ran with a frying pan. You have done your bit. You eat sponge in peace.",
                    "mild_success": "Somebody remembers you from the pancake race and tries to get you up. You point at the cake.",
                    "failure": "Somebody shouts that you did the pancake race, so surely you'll run. A dog finishes your sponge while you argue.",
                },
            ],
            "description": "Cake first, glory later.",
            "critical_success": "While everyone else runs, you win the cake raffle, the tombola and the bag of marbles. It is a good afternoon.",
            "success": "You eat two slices of Victoria sponge in peace and clap at the right moments.",
            "mild_success": "You have a lovely sit down, but a parent says you 'could at least have tried'.",
            "mild_failure": "The cake runs out before you reach the table. You eat a rice cake in shame.",
            "failure": "A passing ball takes your slice out of your hand and a dog finishes it.",
            "critical_failure": "The picnic blanket is, it turns out, the finishing line. You are trampled by twelve parents at once.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S", "money": "-XS"},
        },
        {
            "label": "Run it like the 10K",
            "key": "pace_it_like_the_10k",
            "description": "You've done this distance many times over.",
            "critical_success": "You glide past the man with the stopwatch so smoothly that he asks you to coach him.",
            "success": "An easy, well-paced win. The stopwatch man writes something down and underlines it.",
            "mild_success": "You save your energy for a ten kilometre run. The race is sixty metres. You still take third.",
            "mild_failure": "You're still warming up when it ends.",
            "failure": "Your calf remembers the 10K and refuses.",
            "critical_failure": "You run straight on past the line, out of the gates and halfway home.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conditions": {"experiences": ["ran_a_10k"]},
        },
    ],
}
