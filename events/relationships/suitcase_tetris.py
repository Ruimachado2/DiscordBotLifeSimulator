# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rel_suitcase_tetris [relationships/after_rel_suitcase_tetris.py]: sit_on_the_lid_together on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Suitcase

EVENT = {
    "id": "rel_suitcase_tetris",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Suitcase",
    "description": (
        "You and {partner} are going on holiday for a long weekend and have "
        "one suitcase between you. {partner} has packed it. You have "
        "repacked it. {partner} has repacked your repacking.\n\n"
        "The lid will not close. Neither of you will give up your hat."
    ),
    "options": [
        {
            "label": "Sit on the lid together",
            "description": "Teamwork is a form of love.",
            "critical_success": "The lid closes with a mighty click and you both fall off the bed, laughing. You then find you have packed everything, including a spare hat.",
            "success": "The zip closes, and so does the argument. You hold hands in the taxi like winners.",
            "mild_success": "The suitcase closes, but one sock is left sticking out like a flag. It is the flag of victory.",
            "mild_failure": "It closes, but the zip sounds worried. You both ignore it.",
            "failure": "The zip bursts and a shower of socks hits the ceiling fan. {partner} says it is your fault, which is fair.",
            "critical_failure": "The suitcase explodes and a bottle of shampoo hits the ceiling. The bedroom gets a new look, and so do both of you.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_car"]},
                    "success": "The zip closes. Then you remember you have a car and could have brought three suitcases. You both agree never to speak of it.",
                    "critical_success": "The lid clicks shut at the exact moment you catch each other's eye. You put the case in the car and kiss on the drive.",
                }
            ],
            "checks": {"fitness": 1, "social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Let them win",
            "description": "Take less. Be a better person.",
            "critical_success": "{partner} is so touched by your generosity that they pack your favourite jumper at the top and a surprise chocolate bar in the pocket.",
            "success": "You leave your hat. {partner} gives you a kiss and says you can borrow theirs.",
            "mild_success": "You leave half the books at home. You will survive without them, probably.",
            "mild_failure": "You give up the hat and then find out the forecast is rain. {partner} is smug in a lovely sunhat.",
            "failure": "You leave behind your only pair of good shoes. {partner} says you will manage in your slippers.",
            "critical_failure": "You leave everything you need behind, including the tickets. {partner} is a stern, long-suffering silence on the doorstep.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Buy a second suitcase",
            "description": "A cheat, but a clean one.",
            "critical_success": "The shop has a sale and you get two matching cases for the price of one. {partner} says you are a genius and pays for lunch.",
            "success": "The new suitcase has wheels, a spinning handle and a cup holder. {partner} loves it.",
            "mild_success": "The new case is bright pink. {partner} says it is ideal for finding at the airport.",
            "mild_failure": "The new case is smaller than expected. It fits one slipper and a toothbrush.",
            "failure": "The new case's wheels fall off on the way home. You drag it like a sledge.",
            "critical_failure": "The new case is somebody else's, with a stranger's holiday inside it. {partner} says you are a thief, and a nasty one.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_lost": {
                "critical_failure": "-S",
                "failure": "-S",
                "mild_failure": "-S",
                "mild_success": "-S",
                "success": "-S",
                "critical_success": "-S",
            },
        },
        {
            "label": "Wear the bulky things",
            "description": "Four coats, two hats, one very warm train.",
            "critical_success": "You look so ridiculous that {partner} takes a photo that goes on the fridge for years. The journey is remarkably cosy.",
            "success": "You board the train in a puffy tower of layers. {partner} laughs all the way to the seaside.",
            "mild_success": "You are too hot to speak by the time you arrive, but you have a lot of space in the case.",
            "mild_failure": "You get stuck in the train door in all your layers. A kind stranger gives you a shove.",
            "failure": "You overheat and faint gently onto a luggage rack. {partner} fans you with a magazine.",
            "critical_failure": "Security at the station asks you to remove every layer, one at a time, in public. There are eleven layers.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
    ],
}
