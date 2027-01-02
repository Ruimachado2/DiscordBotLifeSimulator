# The rival needs help: a chance to bury the hatchet, or not.

EVENT = {
    "id": "cast_rival_in_trouble",
    "title": "The Rival Needs Help",
    "description": (
        "It's pouring with rain, and {rival}'s car has broken down outside your house. "
        "They are standing next to it, soaked, holding a jump lead and trying very hard "
        "not to look at your door.\n\n"
        "You have jump leads. You have an umbrella. You have choices."
    ),
    "conditions": {"cast": {"rival": {"max": 2}}},
    "weight": 2,
    "options": [
        {
            "label": "Help them, nicely",
            "conduct": "kind",
            "description": "Be the bigger person.",
            "critical_success": "You fix the car, lend {rival} your umbrella and make them a cup of tea. They look at you like they're seeing you for the first time.",
            "success": "You get the car going. {rival} says thank you, and actually means it. Something has shifted.",
            "mild_success": "The car starts on the third try. {rival} thanks you, a bit stiffly, but they do thank you.",
            "mild_failure": "You try to help, but the jump leads spark and you both jump. The car won't start. {rival} calls a taxi.",
            "failure": "You connect the leads the wrong way round. Something pops. {rival} doesn't say anything. They don't have to.",
            "critical_failure": "You connect the leads wrong, the car gives up entirely and a hubcap rolls away down the hill. {rival} watches it go in silence.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"rival": "+3"}},
        },
        {
            "label": "Help them, smugly",
            "conduct": "selfish",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "rival": "met",
                        },
                        "happened": [
                            {
                                "event": "cast_rival_arrives",
                                "option": "challenge_them_to_a_race",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "'Not so fast today?' you say. {rival} is still upset about the race, and thanks you with a forced smile.",
                    "failure": "You mention the race while you fail to fix it. {rival} calls a tow truck just to get away.",
                },
            ],
            "description": "Help, but make sure they know it.",
            "critical_success": "You fix the car and narrate every step. {rival} grits their teeth and says thank you. You will remember this forever.",
            "success": "You get them going, with a small lesson on looking after cars. {rival} thanks you with a forced smile.",
            "mild_success": "You fix the car and say 'no problem, happens to the best of us'. {rival}'s eye twitches.",
            "mild_failure": "Your smug commentary goes on so long that the battery dies again. {rival} walks home in the rain.",
            "failure": "You can't fix it, but you keep explaining things anyway. {rival} calls a tow truck just to make you stop.",
            "critical_failure": "You lean on the car to look cool and set off the alarm. It won't stop. The whole street comes out to look.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"rival": "+1"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Watch from the window with popcorn",
            "description": "This is better than television.",
            "critical_success": "You watch {rival} push the car up the hill in the rain. It's the best evening of your life. They never find out you were watching.",
            "success": "You enjoy the show in comfort. {rival} gets a tow eventually. You feel fantastic and slightly guilty.",
            "mild_success": "It's fun until you start feeling bad. You don't do anything, but you feel bad. A bit.",
            "mild_failure": "{rival} looks up and sees you with the popcorn. You both freeze. You slowly close the curtain.",
            "failure": "{rival} sees you laughing at the window and tells the whole street at the next residents' meeting.",
            "critical_failure": "{rival} sees you, films you and posts it: 'my neighbour, during my hour of need'. Thousands of people are on their side.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M"},
            "failure_sets": {"cast": {"rival": "-2"}},
        },
        {
            "label": "Send your pet out with an umbrella",
            "description": "Technically helping.",
            "critical_success": "Your pet trots out holding the umbrella perfectly. {rival} bursts out laughing for the first time you've ever seen. The ice breaks.",
            "success": "{rival} loves the pet carrying an umbrella. They wave at your window. You wave back. Weird.",
            "mild_success": "Your pet gets the umbrella halfway, then sits down in a puddle. {rival} carries both of them back to you.",
            "mild_failure": "Your pet takes the umbrella straight past {rival} and into a hedge. Nobody is helped.",
            "failure": "Your pet steals {rival}'s jump leads and runs off with them. {rival} sees which house it runs back to.",
            "critical_failure": "Your pet bites {rival} on the ankle. Gently, but on camera.",
            "conditions": {"pets": {"min": 1}},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"rival": "+2"}},
            "failure_sets": {"cast": {"rival": "-1"}},
            "critical_failure_effects": {"social": -25},
        },
    ],
}
