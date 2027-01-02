# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_banana_hunt [sports_and_competitions/banana_hunt.py]: take_the_suit_off_and_go_home on a big loss (in 3 to 6 days)
#   sport_strawberries_boss [sports_and_competitions/strawberries_boss.py]: walk_with_the_strawberries on a win (in 5 to 12 days)
# --- End of story links ---

# The Fun Run in a Banana Suit

EVENT = {
    "id": "sport_fun_run_banana",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Fun Run in a Banana Suit",
    "description": (
        "You signed up for the charity fun run. You did not realise the fancy dress was compulsory, or that the only suit left was a six-foot banana.\n\n"
        "It is warm, you cannot see your feet, and three runners dressed as strawberries have started calling you 'Boss'."
    ),
    "options": [
        {
            "label": "Run the whole thing",
            "description": "Five kilometres of fruit.",
            "critical_success": "You cross the line first in the fancy dress category and are carried round the field on the shoulders of three strawberries.",
            "success": "You finish with a respectable time and a sticky sort of pride. A child asks for your autograph.",
            "mild_success": "You finish near the back, sweating inside your fruit. The medal is made of chocolate.",
            "mild_failure": "You finish, but the suit sticks to you so thoroughly that it takes two marshals to peel it off.",
            "failure": "You overheat at the three-kilometre mark and have to be fanned by a man dressed as a satsuma.",
            "critical_failure": "You collapse at the finish line into a very soft heap and leave in an ambulance, still dressed as a banana. It is on the radio by teatime.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "health": "-XS", "fitness": "+S"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Walk with the strawberries",
            "description": "No rush. Plenty of chat.",
            "critical_success": "You and the strawberries chat the whole way round and form a firm friendship, a group chat and a plan for next year.",
            "success": "A pleasant stroll in good company. The strawberries share their jelly babies.",
            "mild_success": "You walk and talk, though one strawberry keeps talking about their bunions.",
            "mild_failure": "The strawberries speed up and leave you behind with a man dressed as a carrot.",
            "failure": "You walk the wrong way round the course and meet the leaders head-on.",
            "critical_failure": "You wander off the course and end up at a garden centre, where a woman asks if the banana is for sale.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "stress": "-XS"},
        },
        {
            "label": "Ask the crowd for sponsorship as you go",
            "description": "A banana with a bucket.",
            "critical_success": "The crowd loves you. By the finish your bucket is so full that the charity sends a van.",
            "success": "A good number of people put coins in your bucket. The charity thanks you with a pen.",
            "mild_success": "You collect a small amount, mostly small coins, plus one button.",
            "mild_failure": "The bucket has a hole in it and leaves a trail of coins behind you like a very slow slot machine.",
            "failure": "A seagull steals the bucket, the coins and a fair part of your dignity.",
            "critical_failure": "You are mistaken for an official collector for a different charity. The real one files a complaint.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "happiness": "+S", "money": "+XS"},
        },
        {
            "label": "Take the suit off and go home",
            "description": "Enough bananas for one day.",
            "critical_success": "You slip away to a cafe, order a large breakfast and are given a round of applause by a table of cyclists.",
            "success": "You take the suit off in a bush, put it back on the hook and go home a free person.",
            "mild_success": "You get out of the suit, but the zip jams halfway and you go home looking like a half-peeled fruit.",
            "mild_failure": "The suit is returned late and you have to pay an extra pound.",
            "failure": "The charity phones to ask where its banana is. You say it's on its way. It is, in the sense that you left it on a bus.",
            "critical_failure": "You leave the suit on a bench. When you go back it has gone, and the local paper is printing a call for the 'missing banana hero'.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "money": "-XS"},
        },
        {
            "label": "Run it like your 10K",
            "description": "Fruit or no fruit, you know this.",
            "critical_success": "You break the course record for fruit. There is a plaque now.",
            "success": "You run at a steady speed, nothing goes wrong, and the strawberries follow you all the way home.",
            "mild_success": "You finish well, though nothing in your training covered foam.",
            "mild_failure": "The suit catches the wind and you go backwards on the hill.",
            "failure": "You hurt your ankle at kilometre two, in costume.",
            "critical_failure": "You overheat so grandly that the local paper prints 'Banana Flambé'.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "conditions": {"experiences": ["ran_a_10k"]},
        },
    ],
}
