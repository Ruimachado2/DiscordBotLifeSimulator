# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_lawnmower_grass [alien_abduction/lawnmower_grass.py]: lend_it_the_mower on a win (in 5 to 14 days)
# --- End of story links ---

# The Borrowed Lawnmower

EVENT = {
    "id": "alien_lawnmower_loan",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Borrowed Lawnmower",
    "description": (
        "A small grey visitor is standing by the garden shed, politely holding a "
        "clipboard. It would like to borrow your lawnmower. It has "
        "travelled four light years and the grass on its ship is 'getting "
        "ideas'.\n\n"
        "It has brought a tin of travel biscuits as a deposit."
    ),
    "options": [
        {
            "label": "Lend it the mower",
            "description": "Neighbourly. Interstellar, but neighbourly.",
            "critical_success": "The mower comes back spotless, sharpened and humming a tiny tune. The visitor has also stripes-mowed the lawn into a perfect, faintly glowing chessboard.",
            "success": "The mower comes back clean with a thank-you note and a second tin of biscuits. The lawn has never looked better.",
            "mild_success": "The mower returns a bit shinier, with a faint smell of ozone. The biscuits are a bit odd but edible.",
            "mild_failure": "The mower comes back, but it now only turns left. Mowing the lawn takes all afternoon and goes round in a circle.",
            "failure": "The mower comes back running on something that is definitely not petrol. It leaves a trail of tiny stars across the lawn and you need a new fuel can.",
            "critical_failure": "The mower comes back wearing a little saddle, entirely refusing to be a mower any more. It trots off across the garden and you have to buy a replacement.",
            "money_lost": {"critical_failure": -160},
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "money": "-S"},
        },
        {
            "label": "Offer to mow its grass instead",
            "description": "Safer to keep hold of the mower.",
            "critical_success": "You mow the ship's roof meadow in twenty minutes, and the crew present you with a medal made of a very nice spoon. You feel oddly fit.",
            "success": "You spend a surreal hour mowing a saucer. The visitor takes photos and you are paid in biscuits and good wishes.",
            "mild_success": "The grass on the ship fights back a little, but you win. You come home tired and a bit sunburnt in a colour you cannot name.",
            "mild_failure": "The grass on the ship is faster than it looks. You are chased round the saucer twice before the visitor calls it off.",
            "failure": "You mow a patch the visitor was growing on purpose. It sulks for the rest of the afternoon and you feel awful.",
            "critical_failure": "You mow the ship's welcome mat, a sacred family heirloom. You are escorted off the saucer by seven very cross grey people and a small dog.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "stress": "+S"},
        },
        {
            "label": "Show it how to garden by hand",
            "description": "Scissors, patience and a flask of tea.",
            "critical_success": "The visitor takes to snipping with delight and spends the afternoon at your side. It leaves with a pair of scissors and an invitation to come back for the bank holiday.",
            "success": "You trim the lawn together over a flask of tea. The visitor says it is the best day of its tour.",
            "mild_success": "It is slow work, but the visitor enjoys it. Your knees are less thrilled.",
            "mild_failure": "The visitor snips its own cuff off and then half your sunflower. You tidy up quietly and try not to tell it.",
            "failure": "The visitor tries to eat the clippings. You spend the afternoon explaining what grass is for and what it is not for.",
            "critical_failure": "The visitor gets very attached to the scissors, takes them home and, three days later, a very strange bill for 'trauma' arrives from a faraway planet.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Say the mower is broken",
            "conduct": "shifty",
            "description": "A small lie. A very small one.",
            "critical_success": "The visitor shrugs, repairs the mower for you, and leaves a thank-you note. It now starts first time and you feel deeply guilty.",
            "success": "The visitor sighs, accepts and goes away. Your conscience is only mildly pinched.",
            "mild_success": "The visitor nods sadly, and quietly leaves the biscuits on the doorstep anyway. They taste of guilt but also very good.",
            "mild_failure": "The visitor looks at the mower, sees it is not broken and says nothing, but the silence is incredibly loud.",
            "failure": "The visitor hits the mower with a small silver tool, and it actually breaks. You have to buy a new one.",
            "critical_failure": "The visitor tells all its friends. Your garden is now listed in a galactic guide as 'liars, some grass'. Three more clipboards arrive by the weekend.",
            "checks": {"social": 1},
            "effects": {"stress": "+S", "money": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_noise_complaint",
                                "option": "knock_and_ask_politely",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'Ah,' it says, 'the crew by the waste ground said you were reasonable.' It sighs and goes away. You feel it quite keenly.",
                    "failure": "It hits the mower with a small silver tool and it actually breaks. It will be telling the waste ground crew about you.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_noise_complaint",
                                "option": "hum_back",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'Ah,' it says, 'the crew by the waste ground said you were reasonable.' It sighs and goes away. You feel it quite keenly.",
                    "failure": "It hits the mower with a small silver tool and it actually breaks. It will be telling the waste ground crew about you.",
                },
            ],
        },
    ],
}
