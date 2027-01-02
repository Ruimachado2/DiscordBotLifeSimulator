# The Squirrel Protection Racket

EVENT = {
    "id": "pet_squirrel_racket",
    "title": "Nice Bird Feeder You've Got There",
    "description": (
        "A grey squirrel in a tiny flat cap is sitting on your garden fence. It points at your bird feeder, then at you, then draws one claw slowly across its throat.\n\nA note on the doormat says 'Two bags of nuts a week. Or else.'"
    ),
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Pay up",
            "description": "Two bags of nuts. It's not worth the trouble.",
            "critical_success": "The squirrels are so pleased with your prompt payment that they protect your garden from every other animal in town. Your roses have never been better.",
            "success": "You pay the nuts. The squirrels leave your bird feeder alone. Peaceful, if a little expensive.",
            "mild_success": "You pay, and things are calm, though the price goes up every bank holiday.",
            "mild_failure": "You pay, but the squirrels still knock over your bin. They call it an extra charge.",
            "failure": "The nuts aren't the right kind. The squirrels take the bird feeder as a warning.",
            "critical_failure": "They take the nuts, the bird feeder and your garden gnome. The gnome is sent back in pieces.",
            "checks": {"money": 1},
            "effects": {"stress": "-M", "money": "-S"},
        },
        {
            "label": "Ask the pigeons to protect you",
            "key": "go_to_the_pigeons_for_protection",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "pet_pigeon_post", "option": "write_back"}]
                    },
                    "success": "The pigeons know you: you write back. They take your side at once and the squirrels fold.",
                    "failure": "The pigeons have read your letters and sell you out. Both gangs want paying, and they quote your own handwriting.",
                }
            ],
            "description": "Fight fire with feathers.",
            "critical_success": "The pigeons drive out the squirrel gang and make you their special friend and protector. Every bird in town now bows when you pass.",
            "success": "The pigeons take your side. The squirrels back down. You owe the pigeons a favour, but it's worth it.",
            "mild_success": "The pigeons help, but now they want bread every day. You've swapped one gang for another.",
            "mild_failure": "The pigeons and squirrels go to war in your garden. Your lawn is the battlefield.",
            "failure": "The pigeons sell you out to the squirrels. Both gangs now want paying.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "A full-scale bird and rodent war breaks out on your roof. You have to move out until it's over.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Confront the boss",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_squirrel_keys",
                                "option": "climb_up_after_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The boss has heard you'll climb a chestnut for your keys. It calls off the threat.",
                },
            ],
            "description": "Climb the oak tree. Have words.",
            "critical_success": "You climb the tree and make the squirrel boss an offer it can't refuse. It retires to Spain. You run the garden now.",
            "success": "You reach the top and stare down the boss. It respects your guts and calls off the threat.",
            "mild_success": "You get halfway up, shout a bit, and the squirrels decide you're too much trouble.",
            "mild_failure": "You get stuck halfway up the tree. The squirrels throw acorns at you until dusk.",
            "failure": "A branch snaps and you crash down through the hedge.",
            "critical_failure": "The boss squirrel pushes you off the top branch personally, then adjusts its tiny cap.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Fell out of an oak tree trying to reason with a squirrel crime boss",
        },
        {
            "label": "Take down the bird feeder",
            "description": "Nothing to protect, nothing to pay.",
            "critical_success": "The squirrels shrug and move on. The birds start using your hedge instead and sing at your window every morning.",
            "success": "No feeder, no more demands. The squirrels go next door. Not your problem.",
            "mild_success": "The squirrels leave, but you miss the birds a bit.",
            "mild_failure": "The squirrels see it as an insult and steal your washing.",
            "failure": "The squirrels start charging you for the hedge instead.",
            "critical_failure": "The squirrels take your feeder down for you and put it up in their tree, with a sign saying 'ours'.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS", "mild_failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Ask Gerald to have a word",
            "description": "Small to small.",
            "critical_success": "Gerald goes in alone with the rucksack. The squirrels come out pale and start delivering nuts to YOU.",
            "success": "Gerald has a quiet word on the fence. The flat cap comes off. No more notes.",
            "mild_success": "They agree to one bag a week. Gerald takes a cut.",
            "mild_failure": "Gerald and the boss squirrel talk for hours and seem to get on too well.",
            "failure": "Gerald joins the racket.",
            "critical_failure": "Gerald declares war and uses your kitchen as headquarters.",
            "conditions": {
                "cast": {
                    "hamster": {
                        "min": 1,
                    },
                },
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "sets": {
                "cast": {
                    "hamster": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "hamster": "-1",
                },
            },
        },
    ],
}
