# The Census Goose

EVENT = {
    "id": "admin_census_goose",
    "title": "The Census Goose",
    "conditions": {"flags": ["-goose_lodger"]},
    "description": (
        "There's a knock at the door. On your step is a large grey goose "
        "wearing a lanyard that says 'OFFICIAL CENSUS COLLECTOR'. It is "
        "holding a clipboard in its beak.\n\n"
        "It honks once, which you take to mean 'how many people live "
        "here?'. It has a pen. It is clearly not afraid to use it."
    ),
    "options": [
        {
            "label": "Answer every question honestly",
            "conduct": "honest",
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "You answer forty questions, including the one about having been dead. The goose reads that bit twice, ticks 'returned' and leaves satisfied.",
                    "failure": "The goose's list says you're deceased. It honks at you for impersonating yourself until your neighbours come out to vouch for you.",
                    "critical_failure": "The goose strikes you off the census as dead, firmly, with its own beak. You're not allowed to vote in your own house for a week.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_goose_donation",
                                "option": "write_them_a_proper_receipt",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The goose checks its notes and finds your very proper receipt. It ticks every box before you've answered.",
                },
            ],
            "description": "It's the law, and it's a goose.",
            "critical_success": "The goose is so moved by your honesty that it leaves a feather as a receipt. Your household is entered as 'exemplary'.",
            "success": "You answer forty questions, mostly by nodding. The goose ticks every box and leaves satisfied.",
            "mild_success": "It goes well, apart from question 12, which is just a long honk. You answer 'yes'.",
            "mild_failure": "You misunderstand a honk and list your fridge as one of your children.",
            "failure": "The goose decides you've lied about your age and honks so loudly your neighbours come out to watch.",
            "critical_failure": "You're entered in the census as 'one goose'. The council sends you bread.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "standing": {
                "failure": {"geese": "-1"},
                "success": {"geese": "+1"},
                "critical_success": {"geese": "+1"},
            },
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Fight the goose",
            "description": "Nobody comes to your door with a clipboard.",
            "critical_success": "You win, somehow. The goose bows, hands over the clipboard and walks away with great dignity. You're a legend on the street.",
            "success": "After a frantic scuffle, the goose retreats. You feel powerful. Your arms are covered in beak marks.",
            "mild_success": "It's a draw. You both agree never to speak of it.",
            "mild_failure": "The goose wins on points. You hide behind the sofa for an hour.",
            "failure": "The goose wins easily and leaves you in the hedge. It ticks the box marked 'hostile'.",
            "critical_failure": "The goose calls for backup. Twelve geese arrive in a V formation. It's over quickly.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -30},
            "standing": {
                "critical_failure": {"geese": "-1"},
                "failure": {"geese": "-1"},
                "critical_success": {"geese": "+1"},
            },
            "failure_sets": {"rep": {"council": "-2"}},
            "deadly": "Fought the census goose and lost",
        },
        {
            "label": "Invite it in for tea",
            "description": "It's had a long day of doorsteps.",
            "critical_success": "You and the goose have a wonderful afternoon. It comes back every Christmas with a card signed with a footprint.",
            "success": "The goose drinks its tea delicately from a saucer and seems to soften. It honks warmly on the way out.",
            "mild_success": "The goose is a polite guest, apart from eating a coaster.",
            "mild_failure": "It refuses the tea, takes the biscuit tin and takes the spare room too. You have a lodger.",
            "failure": "It gets into the kitchen and decides it lives there now. It isn't your pet, it won't pay a penny and you're buying its bread.",
            "critical_failure": "It eats your passport, your bank card and the only photo of your nan. Then it unpacks a suitcase. It's staying.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "social": "+S"},
            "standing": {"success": {"geese": "+1"}, "critical_success": {"geese": "+1"}},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"flags": ["goose_lodger"]},
        },
        {
            "label": "Pretend nobody lives here",
            "conduct": "shifty",
            "description": "Lie very still behind the door.",
            "critical_success": "The goose gives up and leaves. As a bonus, you're left off the council tax register for a year.",
            "success": "The goose waits, honks, then moves on to next door. You hear screaming. Not your problem.",
            "mild_success": "It leaves, but posts a note through the door that just says 'I KNOW'.",
            "mild_failure": "It waits at the window, staring. For four hours. You need the loo.",
            "failure": "It finds an open window and comes in. It is very disappointed in you.",
            "critical_failure": "It reports your house as empty. The council moves a new family in while you're still in it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "money": "+XS"},
            "sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Show it your goose paperwork",
            "description": "You still have the carbon copy.",
            "conditions": {
                "happened": [
                    {
                        "event": "thrift_goose_donation",
                        "option": "write_them_a_proper_receipt",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "It reads the copy, bows low and fills in the whole census for you.",
            "success": "One look at your receipt and it stamps the form 'known to us'.",
            "mild_success": "It accepts the copy, but asks question 12 anyway.",
            "mild_failure": "It's the wrong copy. It wants the pink one.",
            "failure": "It takes the carbon copy as evidence and starts again from question one.",
            "critical_failure": "It reads that you once wrote 'gooses' in the margin. Forty geese want a word.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "sets": {"rep": {"council": "+1"}},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
    ],
}
