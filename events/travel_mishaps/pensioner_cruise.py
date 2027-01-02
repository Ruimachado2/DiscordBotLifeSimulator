# Mutiny on the Golden Years

EVENT = {
    "id": "travel_pensioner_cruise",
    "title": "Pensioners in Charge",
    "description": (
        "Your cheap cruise is going well until a gang of pensioners, led by an 87-year-old called Big Margaret, takes control of the ship with knitting needles and a very angry letter.\n\nThe captain has been locked in the sauna. The new course is 'somewhere with a decent buffet'."
    ),
    "options": [
        {
            "label": "Join the pensioners",
            "key": "join_the_mutiny",
            "description": "If you can't beat them, play bingo with them.",
            "critical_success": "Big Margaret makes you Captain. You steer the ship to the best buffet in the Mediterranean and are toasted with sherry every night.",
            "success": "Big Margaret names you First Mate. You run the bingo very strictly and win a tin of shortbread and the crew's eternal respect.",
            "mild_success": "You're accepted, but only as the bingo caller's assistant. You hand out bingo pens and get a slice of cake. It's a start.",
            "mild_failure": "You get one clue wrong on the crossword. The gang lets you fetch the teas but won't tell you the password.",
            "failure": "You fail the joining test: finishing a crossword in pen in under four minutes. As punishment you play a throwing game on deck until sunset.",
            "critical_failure": "You try to cheat on the crossword with a dictionary. Big Margaret confiscates it and sentences you to sit beside Big Margaret at bingo all cruise.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "travel_coach_tour", "option": "join_the_mutiny"}]
                    },
                    "success": "Big Margaret has heard about that coach tour. She names you First Mate on the spot, and you win a tin of shortbread.",
                    "failure": "Big Margaret knows about the coach tour rebellion. She wants to see whether you've improved. You haven't.",
                }
            ],
        },
        {
            "label": "Take the ship back",
            "key": "lead_a_counter_mutiny",
            "description": "Rally the younger passengers. All three of them.",
            "critical_success": "Your conga line takes back the ship's controls and nobody gets hurt. The captain gives you a medal, a cash reward and the ship's wheel to keep.",
            "success": "You take back the ship's controls with a daring conga line. The captain comes out of the sauna, pink and grateful, and gives you a medal.",
            "mild_success": "You take back the ship's controls, but the captain's thanks are brief and the medal turns out to be chocolate.",
            "mild_failure": "You get halfway there before a walking stick trips you. You twist an ankle and are returned to your cabin with a hot water bottle.",
            "failure": "The pensioners see you coming long before you arrive. They have been doing this since before you were born. You are tied up with a very nice scarf.",
            "critical_failure": "The pensioners tie you to the front of the ship with a very long scarf, then knit you into it. You spend three days as a woolly decoration.",
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "+S", "stress": "+S"},
            "failure_effects": {"health": -25, "happiness": "-S"},
        },
        {
            "label": "Negotiate peace",
            "description": "Everyone has a price. Theirs is probably biscuits.",
            "critical_success": "Your treaty is so fair the pensioners make you their ambassador. You get custard creams for life and a commemorative tea towel.",
            "success": "You agree the Treaty of the Pool Deck: endless custard creams, if the pensioners get to steer. Peace at last.",
            "mild_success": "Peace is reached, but only after you agree to a daily quiz. You lose every day, and the custard creams go to the winners.",
            "mild_failure": "You offer rich tea biscuits. It's not an insult, but it's not a deal either. Talks carry on, very slowly, over the ship's loudspeakers.",
            "failure": "You offer digestives. A gasp ripples through the crowd. You have insulted them deeply and are made to walk the (very short, very safe) plank into the pool.",
            "critical_failure": "You offer ginger nuts. A pensioner faints. You're thrown in the deep end and made to tread water while they eat your biscuits.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "-M", "social": "+S"},
        },
        {
            "label": "Hide in the sauna",
            "description": "The captain seems to have the right idea.",
            "critical_success": "You and the captain become best friends. Your skin glows, your stress melts away, and you're offered a free cruise next year.",
            "success": "You and the captain chat while you sweat. By the time the ship docks you are firm friends with very soft skin.",
            "mild_success": "You and the captain have a nice chat, but it's very hot. You come out relaxed and the colour of a tomato.",
            "mild_failure": "The captain spends the whole time talking about knots. Nautical knots. You leave a bit pink and very bored.",
            "failure": "The pensioners turn the sauna up 'to keep the prisoners quiet'. You come out three days later as wrinkly as a raisin.",
            "critical_failure": "The pensioners lock the sauna, turn it up to full and go to bingo for a week. They find one large raisin in your swimming costume.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Captain"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You and the captain become firm friends. Your skin glows, your stress melts away, and you're offered a free cruise next year.",
                }
            ],
            "checks": {"health": 1},
            "effects": {"stress": "-L", "health": "+S"},
            "deadly": "Slow-cooked in a cruise ship sauna",
        },
    ],
}
