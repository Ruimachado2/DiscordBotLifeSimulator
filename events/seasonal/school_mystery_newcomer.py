# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   season_conker_match [seasonal/conker_match.py]: ask_them_straight_out on a win (in 3 to 8 days)
# --- End of story links ---

# The Mysterious Newcomer

EVENT = {
    "id": "season_school_mystery_newcomer",
    "season": "back_to_school",
    "weight": 2,
    "title": "The Mysterious Newcomer",
    "description": (
        "A new term, a new face. This September someone new has arrived in "
        "your life: a new teacher, a new boss or the tutor of the evening "
        "class on the community centre's autumn timetable.\n\n"
        "They wear sunglasses indoors. They already know your name. They "
        "keep looking at the falling leaves outside as if waiting for a "
        "signal."
    ),
    "options": [
        {
            "label": "Ask them straight out",
            "description": '"Who are you, really?"',
            "critical_success": "They take off their sunglasses, laugh and admit they're a retired spy who just wanted a quiet job. They make you their trusted sidekick for the term.",
            "success": "They explain they're simply shy and the sunglasses help. You end up chatting for an hour about conkers. You've made a new friend.",
            "mild_success": "They answer every question with another question, but they smile while doing it. You think it went well.",
            "mild_failure": "They stare at you through the sunglasses for a long time and say 'Interesting.' Then they leave. You are not sure what just happened.",
            "failure": "They mistake your question for a confession and give you extra work 'to keep you busy'. Everyone else sniggers.",
            "critical_failure": "You ask so dramatically that the whole room goes quiet. They calmly reply 'Someone who will remember this.' It's going to be a long term.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Investigate with {friend}",
            "conditions": {"flags": ["best_friend"]},
            "description": "Notebooks, binoculars and a hedge to hide in.",
            "critical_success": "You and {friend} solve the mystery: they're a famous author in disguise, researching a novel. You both appear in it as the brilliant young detectives.",
            "success": "You and {friend} discover they're a champion conker player hiding from their fans. You swear to keep the secret. It's very exciting.",
            "mild_success": "You and {friend} learn that they own seven identical pairs of sunglasses. It's not much, but it's a start.",
            "mild_failure": "You and {friend} spend three evenings in a hedge watching their house. They were at the cinema. The hedge had spiders.",
            "failure": "They catch you both peeking through the window and wave cheerfully. Then they mention it in front of everyone the next morning.",
            "critical_failure": "You and {friend} follow them into a building that turns out to be the police station. Explaining the binoculars takes all afternoon.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"cast": {"reporter": "met"}},
                    "success": "You and {friend} find the newcomer is hiding from {reporter} too. You swear a solemn oath behind the recycling.",
                    "failure": "It turns out to be {reporter} in sunglasses. He has been taking notes on you since September.",
                }
            ],
        },
        {
            "label": "Sit at the front and impress them",
            "description": "First impressions count. So do apples on desks.",
            "critical_success": "You impress them so thoroughly that they declare you 'the only one who understands'. You are given a gold star, a key to a mysterious cupboard and their total respect.",
            "success": "You answer every question and remember every name. They give you a nod of deep approval through the sunglasses.",
            "mild_success": "They notice you, which is good, but they keep calling you by the wrong name. You decide to answer to it.",
            "mild_failure": "You try so hard that you knock a whole pot of autumn leaves off their desk. They pick them up one by one, in silence.",
            "failure": "Your enthusiasm makes them suspicious. They now watch you constantly, and you are fairly sure they're writing notes about you.",
            "critical_failure": "You bring them a polished apple. They are allergic to apples. The ambulance is called, everyone survives, and you are now a legend for the wrong reasons.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Join their 'Advanced Mysteries' night class",
            "description": "The leaflet just says 'Bring a torch'.",
            "critical_success": "The night class turns out to be stargazing, cocoa and secret history. By the end you can name constellations, decode riddles and feel strangely powerful.",
            "success": "The class is brilliant. Each week you solve a new puzzle by torchlight, and you meet a lovely group of people as odd as you.",
            "mild_success": "The class is interesting but mostly involves sitting in the dark. You learn two constellations and one ghost story.",
            "mild_failure": "Your torch runs out of batteries in the first ten minutes. You spend the class listening to the mysteries from under a table.",
            "failure": "The class is just them reading crossword clues aloud, very slowly, by torchlight. You paid for this.",
            "critical_failure": "The night class meets in a cemetery. Your torch dies, the gate locks and you spend the night with the other students, telling each other it's fine.",
            "conditions": {"age": {"min": 18}},
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "intelligence": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
