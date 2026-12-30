# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_use_by_roulette [food_disasters/after_food_use_by_roulette.py]: cook_with_it on a loss (in 2 to 8 days)
#   after_food_use_by_roulette_well [food_disasters/after_food_use_by_roulette_well.py]: cook_with_it on a win (in 2 to 8 days)
# --- End of story links ---

# Use-By Roulette

EVENT = {
    "id": "food_use_by_roulette",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Use-By Roulette",
    "description": (
        "There is a yoghurt in the fridge. Its use-by date was last Tuesday. Or possibly the Tuesday before. "
        "The date has gone a bit fuzzy, in the same way the yoghurt has.\n\n"
        "You are hungry. The yoghurt looks up at you, quietly confident."
    ),
    "options": [
        {
            "label": "Sniff test and eat it",
            "description": "Trust the nose.",
            "critical_success": "It smells perfectly fine and tastes of a very good strawberry. You feel like a person who has beaten the system.",
            "success": "The yoghurt is perfectly fine. You eat it with a faint sense of victory over the supermarkets.",
            "mild_success": "It is a bit sharp, but you finish it and feel okay. Your stomach holds a quiet meeting about it.",
            "mild_failure": "It tastes slightly of the fridge. You finish it anyway and feel a bit queasy for an hour.",
            "failure": "It was a mistake. You spend the evening in a very quiet and deeply humble state.",
            "critical_failure": "The yoghurt takes you down for a day and a half. You make several promises to the bathroom and break none of them.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "health": "-S"},
        },
        {
            "label": "Bin it with ceremony",
            "description": "A moment of silence for the dairy.",
            "critical_success": "You bin it, wash the pot and reward yourself with a fresh one from the shop. It's an unusually peaceful moment.",
            "success": "The yoghurt goes in the bin and you feel a small sense of virtue. You eat toast and call it a win.",
            "mild_success": "You bin it, but find three more, and have to hold a short and sombre sorting.",
            "mild_failure": "The bin lid flips and the yoghurt lands on your slipper. A slow, soft moment follows.",
            "failure": "The pot splits in the bin bag and the leak finds its way to your shoe. Your afternoon smells of regret.",
            "critical_failure": "You find a second, older pot behind it that has grown a form of life. You hold a brief and nervous funeral.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "money": "-XS"},
        },
        {
            "label": "Ask the group chat",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "Your message goes to the wrong chat. Your old PE teacher replies with a thumbs up and 'bin it'.",
                },
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} replies first: a photo of a bin. You bin it, eat toast and feel looked after.",
                    "failure": "{friend} dares you, and tells the chat you called yourself 'brave'.",
                },
            ],
            "description": "Democracy decides what's edible.",
            "critical_success": "Forty-two replies in ten minutes, all of them useful, and one friend turns up with a fresh yoghurt and a hug.",
            "success": "The chat votes it a clear 'no' and sends you recipe ideas for toast. You eat well and feel loved.",
            "mild_success": "The chat is split, so you pick the safe option. A few people send you memes about it.",
            "mild_failure": "Everyone has a different opinion and one friend sends a very long voice note about bacteria.",
            "failure": "The replies are unhelpful, and by the end you have been called 'brave' in a way that does not sound like a compliment.",
            "critical_failure": "Your message goes to the wrong chat. Your boss replies with a thumbs up and 'bin it'.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
        },
        {
            "label": "Cook with it",
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "A master baker knows a sour yoghurt is a gift. The flatbreads puff up like pillows.",
                    "failure": "Even your certificate cannot raise this dough. The yoghurt has beaten a professional.",
                }
            ],
            "description": "Heat fixes everything. Probably.",
            "critical_success": "Your yoghurt flatbreads are a triumph. You wonder why you ever bought bread in the first place.",
            "success": "The flatbreads come out soft and golden. A good meal, and a smug, quiet pleasure at not wasting it.",
            "mild_success": "It makes a perfectly decent marinade. The kitchen smells of something cooked, which is a relief.",
            "mild_failure": "The mixture curdles in the pan and you eat toast again, a little ashamed of your plans.",
            "failure": "The dough will not rise and the pan has to be soaked overnight. The yoghurt has won.",
            "critical_failure": "The yoghurt, once heated, gives off a smell so strong that the downstairs neighbours knock to ask if you are alright.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "money": "-XS", "stress": "+XS"},
        },
    ],
}
