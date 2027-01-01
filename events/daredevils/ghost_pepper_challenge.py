# The Ghost Pepper Challenge

EVENT = {
    "id": "dare_ghost_pepper_challenge",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Last Pepper",
    "description": (
        "A cheerful man at the street food market is selling a single tiny pepper in a "
        "glass dome. The sign says 'Eat it and the meal is free'. Underneath, in smaller "
        "letters: 'Nobody has'.\n\n"
        "A small crowd is holding a bucket of milk. Just in case."
    ),
    "options": [
        {
            "label": "Eat it in one go",
            "description": "Be brave. Be quick.",
            "critical_success": "You chew, swallow and smile. The crowd goes wild, the man bows and the whole market chants your name. Your meal is free for life.",
            "success": "A long pause, one single tear, and the pepper is gone. The man hands over a free meal and a very small trophy.",
            "mild_success": "You finish it but cannot feel your lips for an hour. The free meal is a bit hard to taste.",
            "mild_failure": "You bite half, say a word you do not use, and finish the milk bucket instead. A draw.",
            "failure": "You make a noise no one has heard before and hop around the stall. The man hands you a tissue and a very soft apology.",
            "critical_failure": "You swallow it and your ears go hot. You spend an hour leaning on a lamppost and breathing through a bread roll.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -15},
            "critical_failure_effects": {"health": -30, "stress": 25},
        },
        {
            "label": "Lick it, just a bit",
            "description": "A careful, sensible dare.",
            "critical_success": "You taste a gentle sunshine heat and nothing more. The man says you have a special tongue and gives you a free sauce.",
            "success": "A pleasant warmth, one cough and a round of applause for good manners. A free sample is yours.",
            "mild_success": "A mild burn and a lot of fanning. You rate it nine out of ten, and it is a fair rating.",
            "mild_failure": "Your lip tingles for the rest of the day. You eat your lunch very slowly.",
            "failure": "You lick more than you meant and spend ten minutes with your tongue out like a puppy.",
            "critical_failure": "You sneeze, touch your eye and then lose the rest of the afternoon to a dramatic spell of crying.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Bet a friend they can't",
            "description": "Peer pressure, with a profit.",
            "critical_success": "Your friend eats it, you win the bet and the crowd donates to a new bucket of milk. Everyone is happy.",
            "success": "Your friend gives it a go and you pocket the bet. They only blame you a little.",
            "mild_success": "Your friend eats half and you call it a draw. You split the winnings and a lot of water.",
            "mild_failure": "Your friend refuses, but you still lose a bit on a silly side bet about the pepper's name.",
            "failure": "Your friend eats it, you lose the bet and then you have to carry them to a bench.",
            "critical_failure": "Your friend eats it, cries, forgives nobody and tells everyone it was your idea.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Buy a sensible burrito",
            "description": "Cheese. Gentle cheese.",
            "critical_success": "The burrito is the best thing you have ever eaten. The stall owner beside you is so impressed he gives you a free brownie.",
            "success": "A warm, filling burrito, a bench in the sun and not one tear. Perfect.",
            "mild_success": "The burrito is fine. Slightly too much sour cream, but nobody is hurt.",
            "mild_failure": "The queue is long and the burrito is lukewarm. You eat it and feel boring.",
            "failure": "Your burrito falls apart in your hands and a pigeon takes the lot.",
            "critical_failure": "The burrito is, by mistake, the spiciest thing in the market. You cry anyway and nobody gives you a bucket.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_little_blue_stove",
                                "option": "cook_a_feast",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "A warm burrito on a bench, nearly as good as your campsite sausages.",
                    "failure": "The burrito falls apart and a pigeon takes it. You think wistfully of your little blue stove.",
                },
            ],
        },
    ],
}
