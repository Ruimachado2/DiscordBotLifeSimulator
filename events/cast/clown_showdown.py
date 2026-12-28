# The clown's deep grudge comes to a head: break it, make peace, or give in.

EVENT = {
    "id": "cast_clown_showdown",
    "title": "The Clown Has Taken Over",
    "description": (
        "You wake up to find {clown} has taken over the house. There are hats on every "
        "surface, your photos have clown faces drawn on them, and the telly only shows "
        "the circus channel.\n\n"
        "{clown} sits on your pillow, wearing a crown. 'This is my house now,' it says. "
        "'You can stay. As a lodger.'"
    ),
    "conditions": {"cast": {"clown": {"max": -4}}},
    "weight": 3,
    "options": [
        {
            "label": "Smash it",
            "description": "With the rolling pin. End this.",
            "critical_success": "One clean swing and {clown} shatters into a hundred pieces. The hats vanish. The telly goes back to the news. It's over, for good.",
            "success": "It takes three swings and a lot of shouting, but {clown} breaks. You sweep it up and bury the pieces in four different gardens.",
            "mild_success": "{clown} cracks, and with a long, sad sigh, it's gone. You feel strangely guilty about it for days.",
            "mild_failure": "You swing and miss, and smash the mirror instead. Seven years' bad luck, and {clown} laughed the whole time.",
            "failure": "The rolling pin bounces off {clown} and hits you in the face. It's made of something much harder than porcelain.",
            "critical_failure": "The rolling pin bounces off {clown}, then off the wall, then off your head. You wake up on the floor in a party hat.",
            "checks": {"fitness": 1, "health": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
            "sets": {"cast": {"clown": "gone"}},
            "failure_sets": {"cast": {"clown": "-1"}},
        },
        {
            "label": "Make a peace treaty",
            "description": "Draw up terms. Clowns respect paperwork.",
            "critical_success": "You and {clown} draw up a fifteen-page treaty. It gets the mantelpiece and Sundays, you get everything else. You shake on it, and to your surprise, you start to get on.",
            "success": "After a long negotiation, {clown} agrees to give back the house in return for one hat a month. A fair deal. The war is over.",
            "mild_success": "{clown} signs, in crayon. It's not a friendship, but it's peace.",
            "mild_failure": "{clown} reads the treaty, laughs, and uses it to make a new hat.",
            "failure": "{clown} adds a clause in the small print that gives it your bed, and another that has you paying for its hats. You signed before you noticed.",
            "critical_failure": "You signed the treaty. You did not read the treaty. You now legally have to wear a red nose on Tuesdays.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_clown_birthday",
                                "option": "throw_it_a_proper_party",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You remind {clown} about its birthday party. It goes quiet, takes off the crown, and settles for one hat a month.",
                    "failure": "You mention the party. 'One party,' says {clown}, 'in two hundred years,' and adds your sofa and a very large hat allowance to the small print.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "sets": {"cast": {"clown": "+5"}},
            "failure_sets": {"cast": {"clown": "-1"}},
            "money_lost": {"failure": "-L"},
        },
        {
            "label": "Give in and be its lodger",
            "description": "Honestly, it's nicer to you than most landlords.",
            "critical_success": "Being {clown}'s lodger turns out to be lovely. It makes breakfast, it doesn't charge rent, and it's started to like you.",
            "success": "You move into the spare room. {clown} is a fair landlord, and softens a little now that it's in charge.",
            "mild_success": "Life as a lodger is odd, but quiet. {clown} stops drawing on your photos, at least.",
            "mild_failure": "{clown} is a terrible landlord. The rent is one hat a day, and you're running out of hats.",
            "failure": "{clown} gives you the cupboard under the stairs, and a curfew.",
            "critical_failure": "{clown} rents your bedroom out to three other clowns. They are worse.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"cast": {"clown": "+3"}},
            "failure_sets": {"cast": {"clown": "-1"}},
        },
        {
            "label": "Find the old woman from the car boot sale",
            "description": "She sold it to you. She can take it back.",
            "critical_success": "You find her at the very same car boot sale. She takes {clown} back without a word, hands you 50p and drives off at an alarming speed. It's over.",
            "success": "It takes three Sundays of car boot sales, but you find her. She sighs, takes {clown}, and says 'they always come back to me in the end.'",
            "mild_success": "You don't find her, but you find her daughter, who takes {clown} back very apologetically. It's gone at last.",
            "mild_failure": "You spend every Sunday at car boot sales for a month and only come home with a lot of other people's junk.",
            "failure": "You find her. She laughs, very hard, and drives away. {clown} is waiting on your doorstep when you get home.",
            "critical_failure": "You find her, and she sells you a second clown. It's {clown}'s sister. They get on very well, and they both hate you.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "money": "-S"},
            "sets": {"cast": {"clown": "gone"}},
            "failure_sets": {"cast": {"clown": "-1"}},
            "money_gained": {"critical_success": 1},
        },
    ],
}
