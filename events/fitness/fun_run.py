# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_fun_run [fitness/after_fitness_fun_run.py]: walk_it_in_fancy_dress on a loss (in 2 to 8 days)
# --- End of story links ---

# The Charity Fun Run
# For fit characters. Gym regulars get it more often.

EVENT = {
    "id": "fitness_fun_run",
    "conditions": {"fitness": {"min": 55}},
    "title": "The Charity Fun Run",
    "description": (
        "The local charity fun run is on Sunday: ten kilometres, a medal and "
        "a free banana at the end.\n\n"
        "Half the town is running it dressed as a vegetable."
    ),
    "options": [
        {
            "label": "Run the full 10K",
            "description": "Proper running. Proper medal.",
            "critical_success": "You fly round the course and finish in the top ten. The local paper prints your photo: mid-stride, heroic, slightly sweaty.",
            "success": "You run the whole thing without stopping and cross the line to cheers. The medal is cheap. You will treasure it forever.",
            "mild_success": "You finish, just behind a man dressed as a carrot. You'll never be sure he wasn't faster on purpose.",
            "mild_failure": "You start too fast and spend the last three kilometres walking behind a giant pea. Still, you finish.",
            "failure": "You twist your ankle on a speed bump at kilometre two and watch the rest from the first aid tent with a free banana.",
            "critical_failure": "You follow the wrong arrows and run a completely different route through the industrial estate. Nobody can find you for an hour.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
            "sets": {"experiences": ["ran_a_10k"]},
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "You've done this before, and it shows. You cross the line smiling and hang the new medal beside the old one.",
                    "mild_success": "Not your best 10K. The man dressed as a carrot, the same one, beats you again.",
                    "failure": "The speed bump at kilometre two. You remembered it was there, and still found it. You watch the rest from the first aid tent, where they remember your name.",
                }
            ],
        },
        {
            "label": "Walk it in fancy dress",
            "description": "A banana costume and no time pressure.",
            "critical_success": "Your banana costume wins Best Outfit, raises the most money and gets a hug from Mayor {mayor}. You are the town's favourite fruit.",
            "success": "You stroll round in a banana costume, waving at children and collecting coins. A lovely morning.",
            "mild_success": "Your costume is a hit, though walking ten kilometres in foam is harder than it looks. You finish very hot.",
            "mild_failure": "Your costume blocks your view and you walk into three lamp posts. The children love it. You do not.",
            "failure": "It rains and your banana costume soaks up a bath's worth of water. You finish four hours later, heavier than when you started.",
            "critical_failure": "A dog mistakes your banana costume for a real banana and chases you off the course. Bananas do not run well.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "standing": {"critical_success": {"council": "+1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "success": "People recognise the rock star in the banana suit. You sign autographs all the way round and collect a fortune in coins.",
                    "mild_success": "Half the crowd want photos. You finish very hot and very late.",
                    "failure": "It rains, and the photo of a soggy rock star banana is what your record label sees first.",
                }
            ],
        },
        {
            "label": "Cheer from the side",
            "description": "Sandwiches, a flask and loud encouragement.",
            "critical_success": "Your cheering is so loud and so kind that runners thank you at the finish line. Someone says you got them round. You nearly cry.",
            "success": "You spend a happy morning clapping strangers and eating sandwiches. Everyone's a winner, especially you.",
            "mild_success": "A nice morning, though you clapped so much your hands went numb and you dropped your sandwich.",
            "mild_failure": "You cheer for the wrong friend for an hour. It was a stranger in the same hat.",
            "failure": "You stand in the wrong place and get run into by the entire vegetable section. You're fine. Mostly bruised by peas.",
            "critical_failure": "You're mistaken for a marshal, point everyone the wrong way and accidentally make the race two kilometres longer.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Run it at Brenda pace",
            "description": "Seventy, and never late.",
            "critical_success": "Brenda shouts from the pavement the whole way and you finish ahead of the carrot, the pea and two club runners.",
            "success": "Kicking for your life in a pool has done wonders on land. A strong, cheerful finish.",
            "mild_success": "You miss the water badly, but you wade on to the line.",
            "mild_failure": "Your knees remember how much they hate this and start complaining again.",
            "failure": "You try a high kick at kilometre two and sit down in the road.",
            "critical_failure": "Brenda appears at your side, unsatisfied, and makes you do the whole course again.",
            "conditions": {
                "happened": [
                    {
                        "event": "swim_aqua_aerobics",
                        "option": "keep_up_with_brenda",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "sets": {"experiences": ["ran_a_10k"]},
        },
    ],
}
