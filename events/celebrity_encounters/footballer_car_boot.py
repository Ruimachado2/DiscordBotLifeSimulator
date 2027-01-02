# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_terrys_cup [celebrity_encounters/terrys_cup.py]: haggle_for_the_cup on a win (in 3 to 10 days)
# --- End of story links ---

# The Retired Footballer's Car Boot

EVENT = {
    "id": "celeb_footballer_car_boot",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Retired Footballer's Car Boot",
    "description": (
        "At the car boot sale, Terry 'Tank' Ogilvie, a retired footballer, has a table of old medals, boots and enormous cups. He once scored in a cup final. With his knee.\n\nHis wife has told him to empty the loft. He is very sad to sell every single thing and priced them all at fifty pence."
    ),
    "options": [
        {
            "label": "Bargain for the cup",
            "key": "haggle_for_the_cup",
            "description": "The biggest one left. He is clearly emotional. Do it now.",
            "critical_success": "Terry is so impressed by your bargaining that he lets you have the cup, the boots and a signed knee pad for a pound.",
            "success": "You get the cup for pennies, and he sends you off with a story about how it was once filled with soup.",
            "mild_success": "You get the cup for fifty pence, but have to promise it will 'go to a good shelf'.",
            "mild_failure": "Terry sniffs, refuses and says the cup is not for sale to people who haggle. Then he sells it to you anyway, at full price.",
            "failure": "You keep arguing the price until he cries. He gives you the cup because he gives up, and you feel dreadful.",
            "critical_failure": "You offer ten pence and he bursts into noisy sobs. His wife marches over and makes you buy the whole table.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Ask about the knee goal",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "celeb_terrys_cup",
                                "option": "fill_it_with_soup_for_him",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "'Soup!' he cries, spotting you, and gives you the long version with an "
                    "unnecessary slide tackle.",
                    "failure": "As a friend of the cup, you're asked whether it was really his knee. You "
                    "give the wrong answer.",
                },
                {
                    "conditions": {"flags": ["item_season_ticket"]},
                    "success": "He spots the season ticket poking out of your pocket and tells you the version he only tells real fans. There's a slide tackle and everything.",
                    "failure": "He spots your season ticket and asks which end you sit in. His knee goal was at the other one. It gets heated.",
                },
            ],
            "description": "Let him tell the story. All of it.",
            "critical_success": "Terry acts out the goal across the field, the whole sale joins in, and someone hands him a trophy made from a flowerpot.",
            "success": "He tells the story with passion and an unnecessary slide tackle. You leave full of tea and warm feelings.",
            "mild_success": "He tells the story twice. The second time is slightly different, and neither is boring.",
            "mild_failure": "He tells the story for ninety minutes. You miss the best bits of the sale.",
            "failure": "The story ends in an argument about whether it was really his knee. You are asked for your opinion.",
            "critical_failure": "He demonstrates the knee goal on a stack of old crockery. The stall is now a crime scene.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Buy a single sock",
            "description": "A modest, polite purchase.",
            "critical_success": "It turns out that the sock was worn in the final. Terry gets quietly emotional and tells everybody about it.",
            "success": "It is a very nice sock, and Terry gives you a cheery thumbs-up. You wear it with pride.",
            "mild_success": "It's a sock. It is a perfectly serviceable sock.",
            "mild_failure": "It's a sock, but it has smelled since 1994. You are not sure why you bought it.",
            "failure": "The sock has a hole and a small note saying 'not lucky'. Terry then asks for the fifty pence back as a deposit.",
            "critical_failure": "You buy the sock, and the matching sock turns out to be on a nearby stall at five pounds. You buy that too.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"money": "-XS"},
            "money_lost": {"mild_success": "-XS", "success": "-XS", "critical_success": "-XS"},
        },
        {
            "label": "Challenge him to kick a ball up",
            "key": "challenge_him_to_keepie_uppies",
            "description": "With a rolled-up sock.",
            "critical_success": "You kick it up forty times in a row and Terry says you're 'a natural'. He puts a cup on your head and gives you the sock.",
            "success": "You manage a respectable twelve before Terry cheers. A little crowd gathers.",
            "mild_success": "You get four, which is fine, and he nods approvingly while pretending not to count.",
            "mild_failure": "You get two, and the sock lands in someone's casserole.",
            "failure": "You kick the sock into a stack of jam jars. Terry quickly gets the dustpan.",
            "critical_failure": "You kick a cup off the table instead of the sock. It rolls under a van, and you spend the afternoon on your knees.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_mistaken_athlete",
                                "option": "play_like_your_life_depends_on_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Terry squints. 'You're the Big Steve from the cup final.' You manage twelve and he is deeply honoured.",
                    "failure": "'You scored in a cup final?' says Terry, watching the ball fly into the old junk.",
                },
            ],
        },
    ],
}
