# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_money_penny_floor [money_madness/after_money_penny_floor.py]: persuade_the_manager on a win (in 2 to 8 days)
#   after_money_penny_floor_badly [money_madness/after_money_penny_floor_badly.py]: persuade_the_manager on a loss (in 2 to 8 days)
# --- End of story links ---

# The Penny Floor

EVENT = {
    "id": "money_penny_floor",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Penny Floor",
    "description": (
        "A bank has opened in town with an unusual idea. Its whole floor is covered in pennies, glued down, and the manager says anyone who can pick up a hundred pounds' worth may keep it.\n\n'It is only pennies,' he adds, handing you a very small crowbar. 'There are ten thousand and they are all stuck down very well.'"
    ),
    "options": [
        {
            "label": "Pull up pennies",
            "key": "pry_up_pennies_with_the_crowbar",
            "description": "Slow, tedious and mildly satisfying.",
            "critical_success": "You find that the pennies near the corner are loose. A whole sheet comes away, and you walk out with a small fortune.",
            "success": "After three hours you have a solid pile of pennies. The manager weighs them and nods, slightly impressed.",
            "mild_success": "You gather a decent handful, though your wrist hurts and the crowbar bent a bit.",
            "mild_failure": "You get a few pennies and a splinter. The manager writes your name down on a chart.",
            "failure": "The crowbar slips and removes a penny so hard it pings off a window. The manager makes you pay for the window.",
            "critical_failure": "You pry up one penny, and the floor shifts. A whole panel collapses into a bucket, and you owe for the bucket.",
            "checks": {"fitness": 1, "intelligence": 1},
            "money_lost": {"critical_failure": "-XS", "failure": "-S"},
            "effects": {"money": "+M", "stress": "+XS"},
            "failure_effects": {"health": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_coin_jar_investor",
                                # Not a natural 1: the jar goes quiet, or is eaten.
                                "outcome": ["win", "mild_failure", "failure"],
                            }
                        ]
                    },
                    "success": "The coin jar coaches you from your bag. Three hours later you have a solid pile, and it takes a management fee.",
                    "failure": "The coin jar shouts advice from your bag. The crowbar slips and a penny flies off and hits a window.",
                }
            ],
        },
        {
            "label": "Persuade the manager",
            "description": "A bank needs happy customers.",
            "critical_success": "The manager is so charmed that he hands you a bag of ready-sorted pennies and a free pen. Customers clap.",
            "success": "He lets you have a slice of the floor by the door. It is the best slice, and he refuses to say why.",
            "mild_success": "He lets you have a small corner, if you promise not to tell the other customers.",
            "mild_failure": "He listens, nods, and offers you a leaflet about savings. That is not what you asked for.",
            "failure": "He says the floor is part of what makes the bank special and he will not discuss it. He is very firm.",
            "critical_failure": "He takes offence at the idea and puts a penny in your hand, then says you are banned from the bank.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "social": "+S"},
        },
        {
            "label": "Admire it and leave",
            "description": "A floor of pennies is art. Art is free.",
            "critical_success": "A passing artist agrees. You chat for an hour and he sells you a sketch of the floor for almost nothing.",
            "success": "You take a photo, buy a coffee and enjoy the odd sight. It is a nice little outing.",
            "mild_success": "You admire the floor and nobody bothers you. A child asks if it is real, and you say yes.",
            "mild_failure": "You step back and onto a stray penny. It pings, and a small crowd stares at you.",
            "failure": "You stare so long that you miss your bus. Then you miss the next one, and the one after.",
            "critical_failure": "You stare at the floor so long that the security guard asks you to move along. He is not rude, but he is firm.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"success": "-XS", "critical_success": -1},
        },
        {
            "label": "Open an account with one penny",
            "description": "Start small. Start extremely small.",
            "critical_success": "The bank is so touched by your single penny that it gives you a toaster. It is a perfectly good toaster.",
            "success": "They open the account and give you a leaflet. The leaflet is more valuable than the penny, and you keep it.",
            "mild_success": "The account is opened with a tiny ceremony. Interest is calculated at a hundredth of a penny a year.",
            "mild_failure": "The clerk is polite but says an account needs at least two pennies. You are one short.",
            "failure": "The clerk spends twenty minutes searching for a form for one penny. There isn't one, so he makes one.",
            "critical_failure": "The bank says your penny is fake. A short, very serious talk follows, and they keep your penny as evidence.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+XS", "happiness": "+S"},
        },
    ],
}
