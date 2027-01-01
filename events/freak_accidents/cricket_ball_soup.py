# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_cricket_ball_soup [freak_accidents/after_freak_cricket_ball_soup.py]: hold_out_your_hand_and_shout_howzat on a win (in 2 to 8 days)
# --- End of story links ---

# The Cricket Ball Soup

EVENT = {
    "id": "freak_cricket_ball_soup",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Cricket Ball Soup",
    "description": (
        "You are sitting in the garden with a bowl of tomato soup, "
        "enjoying a rare bit of sun. Beyond the fence, the village cricket "
        "match is in full swing.\n\n"
        "There is a crack, a distant cry of 'Six!' and a small red shape "
        "appears in the sky, getting larger."
    ),
    "options": [
        {
            "label": "Catch it with your bowl",
            "text_variants": [
                {
                    "conditions": {"experiences": ["juggling"]},
                    "success": "Juggler's hands: you catch the ball in the bowl, the soup goes up, and you catch that too.",
                    "failure": "You try to juggle the ball, the bowl and the spoon. You get a full lukewarm tomato shower.",
                }
            ],
            "description": "Hold steady. Hold the soup.",
            "critical_success": "The ball lands in the bowl with a soft plop and not a drop spills. The whole cricket team applauds and gives you a free pint voucher.",
            "success": "You catch it and only half the soup escapes. The fielder jogs over to say thank you and offers a handshake.",
            "mild_success": "The ball lands in the soup and splashes, mostly onto you. Still, it was caught.",
            "mild_failure": "The ball bounces off the rim, takes the spoon and lands in the flowerbed. The soup is now mostly on the patio.",
            "failure": "The ball hits the bowl, the soup goes up and you get a full lukewarm tomato shower.",
            "critical_failure": "The ball lands in the soup, bounces and hits you on the elbow. You spend the afternoon being checked over by a retired nurse in whites.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "health": "-S", "social": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Dive for cover under the table",
            "description": "Dignity can wait.",
            "critical_success": "The ball whistles overhead, smashes only a gnome and you emerge with a bowl of perfect soup and a clear conscience.",
            "success": "You dive, the ball lands harmlessly in the lettuce and you carry on eating, quite pleased.",
            "mild_success": "You hit the lawn with a thud and the soup survives, mostly. The ball lands on the shed.",
            "mild_failure": "You bang your head on the table as you duck. The ball misses by miles.",
            "failure": "You duck the wrong way and the ball bounces right where you were. The soup tips onto your lap.",
            "critical_failure": "You dive, upset the table and sit in the soup, while the ball goes through the greenhouse. Both need clearing up.",
            "checks": {"fitness": 1},
            "effects": {"stress": "+S", "health": "-XS", "happiness": "-XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hold out your hand and shout 'Howzat'",
            "description": "Own the moment.",
            "critical_success": "You catch the ball one-handed, mid-shout. The umpire raises a finger on your behalf and you are made honorary captain.",
            "success": "The ball smacks your palm with a sting and you hold on. The crowd on the other side of the fence goes wild.",
            "mild_success": "You drop it after a second, but the shout was excellent and nobody forgets it.",
            "mild_failure": "The ball goes through your fingers and into the soup. Everyone sighs together.",
            "failure": "You miss, your hand stings and the ball lands in the water butt. You get the blame.",
            "critical_failure": "You shout 'Howzat' and look up to enjoy it. The second ball catches you between the eyes. The umpire, who is also the vicar, gives you out.",
            "deadly": "Stopped a cricket ball with their head, shouting 'Howzat'",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+S", "social": "+M", "health": "-XS"},
        },
        {
            "label": "Carry on eating and ignore it",
            "description": "Soup is soup.",
            "critical_success": "The ball lands in the flowerbed. You finish your soup in perfect calm and are later told it was a six and a fine one.",
            "success": "The ball lands behind you and nothing happens. You finish your lunch and sigh with contentment.",
            "mild_success": "The ball lands nearby with a thump and you flinch, then carry on eating.",
            "mild_failure": "The ball lands on the patio and rolls into your sandal. You eat the rest standing on one foot.",
            "failure": "The ball lands in the bowl after all, and a fielder climbs your fence to retrieve it from your lunch.",
            "critical_failure": "The ball hits the table leg and the soup flies up and lands, accurately, in your lap. The cricket team sends a get-well fruit basket.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
