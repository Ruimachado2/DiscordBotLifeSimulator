# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fitness_gavin_rematch [fitness/gavin_rematch.py]: take_the_wager, tie_the_pedometer_to_the_dog on a win (in 7 to 16 days)
# --- End of story links ---

# The Step Count Wager

EVENT = {
    "id": "fitness_step_count_wager",
    "faction": "neighbours",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Ten Thousand Steps",
    "description": (
        "Gavin from next door has bet you ten pounds that you cannot walk ten thousand steps a day for a week. He has bet it loudly, in the street, with a pedometer (step counter) on his wrist and an excited look in his eye.\n\nIt is Monday. You are on three hundred."
    ),
    "options": [
        {
            "label": "Take the bet",
            "key": "take_the_wager",
            "description": "Walk everywhere. Everywhere.",
            "critical_success": "You smash it every day, find three new parks and a quiet café, and Gavin pays up in coins while muttering about the pedometer.",
            "success": "A week of brisk walks and a nice tan. You win the ten pounds and a surprising amount of energy.",
            "mild_success": "You hit it on five days out of seven and Gavin calls it a draw. You settle for a pint of lemonade.",
            "mild_failure": "You stop at six thousand every day, quite pleased, and Gavin takes the ten pounds with a big show.",
            "failure": "You lose by nine steps on the last night and pace the kitchen at midnight. It does not count, apparently.",
            "critical_failure": "You walk so far on Wednesday that your feet hurt terribly. You limp for the rest of the week.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"fitness": "+M", "money": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"failure": -10, "mild_failure": -10},
        },
        {
            "label": "Tie the pedometer to a neighbour's dog",
            "key": "tie_the_pedometer_to_the_dog",
            "description": "A creative solution.",
            "critical_success": "The dog is delighted, you are delighted and the pedometer reads fifty thousand. Gavin has to admit you won, and the dog gets a sausage.",
            "success": "The dog does a fantastic job and the number is huge. Gavin says it is cheating, but he pays.",
            "mild_success": "The dog sits down a lot but still does well. You split the money with the dog, in snacks.",
            "mild_failure": "The dog chases a squirrel and the pedometer is lost in a bush. A good effort, all the same.",
            "failure": "Gavin sees the dog wearing it and says you cheated. You owe him ten pounds and an apology to the dog.",
            "critical_failure": "The dog takes the pedometer to the park and buries it. Gavin says that means you lose.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+M"},
        },
        {
            "label": "Make it a street challenge",
            "description": "Everyone loves a competition.",
            "critical_success": "The whole street joins in. By Friday there is a leaderboard, a tea trolley and a lot of people walking in circles together.",
            "success": "A dozen neighbours sign up and the whole road looks healthier. A new tradition begins.",
            "mild_success": "Three neighbours join and one cheats. It is a fun week and a bit of exercise.",
            "mild_failure": "The challenge slowly stops on Wednesday. The leaderboard is left in the rain.",
            "failure": "Two neighbours fall out over whether one step counts. The whole street picks sides.",
            "critical_failure": "The argument about the leaderboard ends up with lawyers. A stranger joins by accident and refuses to leave.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "fitness": "+S"},
        },
        {
            "label": "Decline politely",
            "description": "Gavin can keep his ten pounds.",
            "critical_success": "Gavin offers an apology, respects your boundaries and brings over a lemon drizzle. You feel quite smug and very full.",
            "success": "You say no, you go back inside, and you spend a peaceful week doing nothing in particular.",
            "mild_success": "Gavin tuts and goes away. He will bring it up again next year, but you live with that.",
            "mild_failure": "Gavin tells the whole street you are scared of walking. It is an odd rumour, but it takes hold.",
            "failure": "Gavin hands you a certificate that says 'Chicken'. You hang it in the hall out of spite.",
            "critical_failure": "Gavin begins to walk past your window every hour, counting loudly. It goes on all week.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
