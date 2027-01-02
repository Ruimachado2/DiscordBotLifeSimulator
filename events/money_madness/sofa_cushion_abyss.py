# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_money_sofa_cushion_abyss [money_madness/after_money_sofa_cushion_abyss.py]: grab_a_handful_and_pull_out on a loss (in 2 to 8 days)
#   after_money_sofa_cushion_abyss_well [money_madness/after_money_sofa_cushion_abyss_well.py]: grab_a_handful_and_pull_out on a win (in 2 to 8 days)
# --- End of story links ---

# Down the Back of the Sofa

EVENT = {
    "id": "money_sofa_cushion_abyss",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Down the Back of the Sofa",
    "description": (
        "You reach down the back of the sofa for a lost 20p and keep going. And going. "
        "Your whole arm is in. It's warm down there, and you can feel coins. Lots of coins. "
        "Possibly every coin anyone has ever lost down a sofa, anywhere.\n\n"
        "Something down there just jingled at you."
    ),
    "options": [
        {
            "label": "Grab a handful and pull out",
            "description": "Quick and sensible.",
            "critical_success": "You pull out a fistful of gold coins, three pound coins and a long-lost winning lottery ticket. What a sofa.",
            "success": "You come out with a good handful of change. Enough for a takeaway and then some.",
            "mild_success": "You pull out 85p, a hairgrip and a crisp from 2011. Not bad.",
            "mild_failure": "You pull out a single button and a strong sense of being watched.",
            "failure": "Something down there pulls back. You lose a sleeve and a ring.",
            "critical_failure": "You pull out a foreign coin that turns out to be cursed. Every sofa you sit on now eats your keys.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "happiness": "+S"},
        },
        {
            "label": "Turn the sofa upside down",
            "description": "Let things fall out by themselves.",
            "critical_success": "The sofa coughs out a waterfall of coins onto the carpet. You sit in the pile laughing like a pirate.",
            "success": "A satisfying shower of coins hits the carpet. The sofa seems relieved, honestly.",
            "mild_success": "A modest trickle of coins and a remote control you replaced last year.",
            "mild_failure": "Nothing falls out. When you turn the sofa back, it's in a mood and very lumpy.",
            "failure": "The sofa falls on you. You spend an hour underneath it, while the coins jingle as if laughing at you.",
            "critical_failure": "The sofa won't turn back. It's upside down forever now, and you have to sit on the floor.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"money": "+M", "fitness": "+S"},
            "failure_effects": {"health": -20},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "home_missing_remote"}]},
                    "success": "A satisfying shower of coins, and a remote control. You're not even looking for one this time. The sofa seems relieved.",
                    "failure": "The sofa falls on you. From underneath you can see a remote. You are not going through all that again.",
                }
            ],
        },
        {
            "label": "Leave it alone",
            "description": "Some sofas are best left unexplored.",
            "critical_success": "Leaving the sofa's secrets alone pays off. You find a tenner in your coat pocket the next morning. The sofa is saying thank you.",
            "success": "You sit on the sofa and watch telly instead. It's very comfortable. It seems grateful.",
            "mild_success": "You leave it. You still wonder, late at night, how much was down there.",
            "mild_failure": "Your curiosity keeps you awake for three nights in a row.",
            "failure": "A friend goes in instead and comes out rich. They buy a new sofa. You're sitting on the old one.",
            "critical_failure": "The sofa gets impatient and eats your phone, your keys and a slipper while you sleep.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Go in after the deepest coin",
            "description": "Head first. Into the cushions.",
            "critical_success": "You come back from deep inside with a chest of coins from every century, and good wishes from an old man who lives in the sofa.",
            "success": "You climb out of the sofa an hour later covered in fluff and clutching a bag of treasure.",
            "mild_success": "You find a fair bit, though you come out a different colour and smelling of biscuits.",
            "mild_failure": "You get stuck at the shoulders. Your family pull you out by the ankles, coinless.",
            "failure": "You fall much further than a sofa should allow, and climb out bruised hours later in the cushion of a stranger's sofa.",
            "critical_failure": "The cushions close over your head. All anyone hears is a faint jingle.",
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Lost forever down the back of the sofa",
        },
    ],
}
