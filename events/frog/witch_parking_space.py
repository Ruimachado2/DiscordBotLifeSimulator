# The Witch's Parking Space

EVENT = {
    "id": "frog_witch_parking",
    "conditions": {"form": "human", "cast": {"witch": "unmet"}},
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.12,
    "once": True,
    "title": "The Witch's Parking Space",
    "description": (
        "You're standing in the last space in the supermarket car park, "
        "minding your own business, when an old woman on a broomstick "
        "lands right next to you.\n\n"
        "'That,' she says, pointing a gnarled finger, 'is MY space. Ask anyone "
        "about {witch}.' There is a small sign that says 'RESERVED: WITCH'. You "
        "hadn't noticed it."
    ),
    "options": [
        {
            "label": "Get out of the way at once",
            "key": "move_the_car_straight_away",
            "description": "Grovel. Apologise. Shift.",
            "critical_success": "The witch is so charmed by your grovelling that you get a cough sweet, a spell for perfect parking and a broom-shaped air freshener.",
            "success": "She softens and gives you a cough sweet. It cures a cold you didn't know you had.",
            "mild_success": "The witch accepts your apology but wants the space swept. You do it with the broomstick, which keeps trying to fly off with you.",
            "mild_failure": "You move, but you trip over the broomstick on the way. One flick of the wand later, you're a frog. A slightly apologetic frog.",
            "failure": "You move too slowly. She waves her wand. You are now very small, very green and very moist.",
            "critical_failure": "You step back into the witch's trolley of potions. Several spells go off at once. You're a frog, a bit purple, and briefly able to see through time.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "health": "+XS"},
            "sets": {"cast": {"witch": "+1"}},
            "failure_sets": {"form": "frog", "cast": {"witch": "-1"}},
        },
        {
            "label": "Argue about the signage",
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You know the parking bylaws; you voted on them. She's so impressed she offers you a job as her lawyer.",
                    "failure": "'Councillor, are you?' she says. 'Then you should have known.' Ribbit.",
                }
            ],
            "description": "That sign is far too small. Legally.",
            "critical_success": "You argue so brilliantly that the witch hires you as legal counsel for the whole coven, with a generous retainer and a cloak.",
            "success": "You win the argument on a technicality. She's so impressed she offers you a job as her lawyer.",
            "mild_success": "You win on a technicality. The witch pays you to repaint the signage, which is the most stressful paid work you've ever done.",
            "mild_failure": "You quote the parking regulations. The witch quotes a spell. Ribbit. At least you were right about the sign.",
            "failure": "She doesn't care about technicalities. Ribbit.",
            "critical_failure": "You threaten to sue. You're turned into a frog, and a tiny sign is stuck on your back that says 'RESERVED: WITCH'.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "money": "+M"},
            "sets": {"cast": {"witch": "+1"}},
            "failure_sets": {"form": "frog", "cast": {"witch": "-1"}},
        },
        {
            "label": "Offer to carry her shopping",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_allotment_witch",
                            }
                        ],
                    },
                    "success": "It's the witch from plot 14. She lets you keep the space, for old marrow's sake, and teaches you a spell for finding lost keys.",
                    "failure": "It's the witch from plot 14, and she hasn't forgotten the marrow business. You drop a live toad. Ribbit.",
                    "critical_failure": "The witch from plot 14 takes one look at you with her toads all over the tarmac and settles every old allotment score at once. Ribbit.",
                },
            ],
            "description": "Win her over with good manners.",
            "critical_success": "You carry the shopping so gracefully that the witch teaches you three spells and gives you a parking space of your own, with your name on it.",
            "success": "She lets you keep the space and teaches you a spell for finding lost keys. It works every time.",
            "mild_success": "You carry everything to the broom, but one of the live toads bites you. You keep the space and get a plaster with a spell written on it.",
            "mild_failure": "You carry the shopping fine, but you sneeze on the newts. The witch takes it personally. You are now a frog, sitting in the trolley seat.",
            "failure": "Her shopping includes live toads. You drop one. She takes it personally.",
            "critical_failure": "You drop the whole bag. Toads escape, a potion explodes and you're turned into a frog, then popped in the shopping bag with the toads.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"cast": {"witch": "+1"}},
            "failure_sets": {"form": "frog", "cast": {"witch": "-1"}},
        },
        {
            "label": "Drive off immediately",
            "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
            "description": "Jump in your car and go. Right now.",
            "critical_success": "You speed off as the spell hits a lamppost behind you. The lamppost is now a lovely oak tree, and you find a free space round the corner.",
            "success": "You screech out of the car park. In the mirror you see her shrug and park in the disabled bay instead.",
            "mild_success": "You get away, but the spell clips your aerial. It's now a small reed that only picks up one station: frog radio.",
            "mild_failure": "The spell catches your bumper. The car now croaks whenever you brake and needs a new bumper, which is expensive and green.",
            "failure": "The spell catches your car instead. You now own a frog-shaped car. It hops at traffic lights.",
            "critical_failure": "The spell hits the car full on. It hops on the motorway and eats your sat nav. The mechanic just laughs and sends a very large bill.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-M", "happiness": "+S"},
            "money_lost": {"mild_success": "-S", "critical_failure": -170},
            "sets": {"cast": {"witch": "-1"}},
            "failure_sets": {"cast": {"witch": "-1"}},
        },
    ],
}
