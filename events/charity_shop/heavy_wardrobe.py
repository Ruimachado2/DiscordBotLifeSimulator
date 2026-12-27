# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thrift_wardrobe_friday [charity_shop/wardrobe_friday.py]: take_it_apart_first on extreme failure (in 1 to 4 days)
# --- End of story links ---

# The Very Heavy Wardrobe

EVENT = {
    "id": "thrift_heavy_wardrobe",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Very Heavy Wardrobe",
    "description": "A wardrobe has been donated, and it needs to get up the charity shop stairs. It's solid oak, the stairs are narrow, and something inside it shifts when you tilt it.",
    "options": [
        {
            "label": "Take the bottom end",
            "description": "Lift with the knees.",
            "critical_success": "Up it goes in one glide. The manageress declares you a marvel and finds a tip in the petty cash.",
            "success": "You heave it up, red-faced and victorious.",
            "mild_success": "It gets halfway and lives there now.",
            "mild_failure": "It slides back two stairs onto your foot.",
            "failure": "Your back goes with a noise like a dry twig.",
            "critical_failure": "It comes down the stairs on top of you with all the grace of a bus.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-L"},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "deadly": "Took the bottom end of a charity wardrobe.",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Take it apart first",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_wardrobe_friday",
                                "option": "rebuild_it_while_he_waits",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've built one of these with its donor watching. This one is child's play.",
                    "mild_failure": "Seven screws left over again. You'd hoped you were past that.",
                },
            ],
            "description": "Think, then lift.",
            "critical_success": "Behind the back panel is a bundle of old notes, and the shop insists you keep a share.",
            "success": "Flat-packed by hand and rebuilt upstairs. Genius.",
            "mild_success": "It goes back together with one door on upside down.",
            "mild_failure": "You have seven screws left over and it sways.",
            "failure": "A panel springs out and clouts you on the nose.",
            "critical_failure": "It can't be put back together. The donor wants to visit it on Friday, and you're covering the damage.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Open it and see what shifted",
            "description": "Curiosity first.",
            "critical_success": "A fur coat, a smell of pine and a purse of gold coins. You close the door gently on the distant snow.",
            "success": "It's a single hanger, swinging. You feel you've earned a sit down.",
            "mild_success": "It's a moth the size of a paperback, who leaves with some dignity.",
            "mild_failure": "Nothing there, and the door swings into your eye.",
            "failure": "Something inside pulls the door shut and won't give your scarf back.",
            "critical_failure": "You climb in to check and it's an hour before anyone lets you out.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"happiness": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Order a goose to take the top end",
            "description": "You still have the medal voice.",
            "critical_success": "Twelve geese report for duty, the wardrobe floats upstairs and a passer-by pays to see it again.",
            "success": "A crisp honk, a smooth lift, and up it goes.",
            "mild_success": "Up it goes, with a goose still inside.",
            "mild_failure": "The goose supervises while you do both ends.",
            "failure": "The goose orders you to take the top end.",
            "critical_failure": "The geese march it out of the shop and down the high street.",
            "conditions": {
                "happened": [
                    {
                        "event": "thrift_outranked_goose",
                        "option": "give_it_a_sensible_order",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
