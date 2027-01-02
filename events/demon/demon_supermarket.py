# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_demon_supermarket [demon/after_demon_supermarket.py]: enter_him_in_the_free_tasting on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Pib, the mischievous demon (data/demon.py), comes along to the big shop.

EVENT = {
    "id": "demon_supermarket",
    "title": "Pib Comes Shopping",
    "description": (
        "You only went out for milk, but Pib has climbed into the trolley and won't "
        "get out. He's already eaten a grape from every bunch, renamed the self-service "
        "tills, and told the man on the fish counter that the haddock is looking at him."
    ),
    "conditions": {"flags": ["demon_haunting"]},
    "options": [
        {
            "label": "Let him push the trolley",
            "description": "Give him a job. Maybe he'll behave.",
            "critical_success": "Pib steers like a racing driver, finds every yellow sticker in the shop and saves you a fortune. A small child asks for his autograph.",
            "success": "He's a surprisingly good trolley driver and spots three bargains you'd have walked past.",
            "mild_success": "He takes the corners too fast, but you get round, and only one pyramid of tins comes down.",
            "mild_failure": "He does wheelies down the cereal aisle. The manager follows you to the tills.",
            "failure": "He crashes into the wine display. The smell lingers, and so does the bill.",
            "critical_failure": "He starts off with you in the trolley, out of the door and down the hill at top speed. He hops off at the canal. You're wedged in by the multipack crisps.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "deadly": "Run into the canal by a demon with a trolley",
        },
        {
            "label": "Pretend he isn't yours",
            "conduct": "shifty",
            "description": "'Whose demon is this? Anyone? No?'",
            "critical_success": "It works so well that a lovely couple tries to adopt him. Pib, flattered, signs nothing but enjoys the attention. You shop in peace.",
            "success": "You walk briskly away and finish the shopping alone. He catches up at the doors, sulking.",
            "mild_success": "Nobody believes you, but they're too polite to say so.",
            "mild_failure": "Pib shouts 'MUM!' at you across the whole shop.",
            "failure": "Pib tells everyone in the queue your full name, your address and your PIN. You change your PIN.",
            "critical_failure": "He calls the tannoy: 'Would the owner of a small red demon please come to customer services.' Everyone watches you go.",
            "difficulty": "easy",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Enter him in the free tasting",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "demon_bake_off",
                            }
                        ],
                    },
                    "success": "Fresh from his baking phase, Pib gives detailed notes on every sample. The woman on the stall writes them down. You get a free yoghurt.",
                    "failure": "Pib says the samples are 'soggy on the bottom', then eats the tray to make sure.",
                },
            ],
            "description": "There's a lady with cheese on sticks. Let him at it.",
            "critical_success": "Pib's honest reviews are so funny that the cheese lady hires you both for the weekend tasting. You get paid in money and Stilton.",
            "success": "He tries everything and makes a new friend. You get ten minutes of peace and a free yoghurt.",
            "mild_success": "He eats the whole plate, but the cheese lady thinks he's sweet. You leave with a voucher.",
            "mild_failure": "He tells the cheese lady her Brie 'tastes of feet'. She's upset. You buy some to make up for it.",
            "failure": "He eats the cocktail sticks too. Then the tray. Then a bit of the table.",
            "critical_failure": "He breathes on the cheese and it all goes mouldy at once. It's the expensive kind. You pay for the lot.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "money_gained": {"mild_success": "+XS", "critical_success": "+S"},
            "money_lost": {"critical_failure": -160},
        },
        {
            "label": "Go home without the milk",
            "description": "It's not worth it. Black tea it is.",
            "critical_success": "You turn round at the door. Pib, bored, wanders off to annoy the pigeons, and you find a pint of milk on the doorstep from a kind neighbour.",
            "success": "You go home. Black tea isn't so bad, and the house is quiet for an hour.",
            "mild_success": "You leave empty-handed. Pib's disappointed, which is honestly a good thing.",
            "mild_failure": "Pib follows you home with a trolley he didn't pay for. Now you have a trolley.",
            "failure": "You get home and find Pib has filled the fridge with 400 tins of anchovies, all on your card.",
            "critical_failure": "The shop's CCTV catches you 'leaving with a demon'. You're banned for a month, and you still have no milk.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
    ],
}
