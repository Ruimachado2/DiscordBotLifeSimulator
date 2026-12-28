# The Heron

EVENT = {
    "id": "frog_heron",
    "forms": ["frog"],
    "weight": 0.8,
    "title": "The Heron",
    "description": (
        "A long shadow falls across the pond. You look up. A heron is "
        "standing very still at the edge of the water, looking down at "
        "you with great interest.\n\n"
        "It is the tallest thing you have ever seen. It is licking its "
        "beak. Herons can't lick their beaks. This one is managing."
    ),
    "options": [
        {
            "label": "Dive to the bottom of the pond",
            "description": "Deep and dark and safe.",
            "critical_success": "You dive, find a lost garden gnome at the bottom and hide behind it. The heron gets bored, and you now own a lovely gnome to sit on.",
            "success": "You hide in the mud for an hour. When you come up, the heron has gone off to bother some goldfish.",
            "mild_success": "You hide in the mud and the heron leaves, but you're stuck up to your eyeballs and have to wiggle free for an hour.",
            "mild_failure": "You dive into four inches of water and the heron gets one peck in before you wriggle under a plant pot. You're bruised but uneaten.",
            "failure": "The bottom of the pond is only four inches deep. It's a garden pond.",
            "critical_failure": "You bounce off the pond liner straight into the heron's beak. It only lets go when a cat leaps the fence. You limp away, battered, very nearly lunch.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-L"},
        },
        {
            "label": "Explain that you're actually a person",
            "description": "Surely it will understand.",
            "critical_success": "The heron understands every croak. It apologises, offers you a lift on its back and drops you at a much nicer pond with no herons in it.",
            "success": "The heron tilts its head, considers this, and leaves. It doesn't want the paperwork.",
            "mild_success": "The heron decides you're too much paperwork, but gives you a peck on the way out, just to make a point.",
            "mild_failure": "It hears 'lunch', but you're slippery. It drops you on the bank and you hop off with a beak-shaped bruise.",
            "failure": "It hears 'ribbit ribbit ribbit'. It hears 'lunch'.",
            "critical_failure": "It swallows you, then coughs you back up because you won't stop croaking from inside. You're alive, sticky and very quiet for a week.",
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "You mention {partner}, the dentist on Tuesday and your star sign. The heron decides that anyone with that much going on would be stringy.",
                    "mild_failure": "The heron half believes you. It takes one foot's worth of you to think about it, then puts you back.",
                }
            ],
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Eaten by a heron while explaining they were really a person",
        },
        {
            "label": "Play dead",
            "description": "Belly up. Very convincing.",
            "critical_success": "You play dead so convincingly that the heron holds a small funeral and flies off in mourning. You attend, briefly, then sneak away.",
            "success": "The heron prods you, decides you're past your best, and wanders off.",
            "mild_success": "The heron prods you, tosses you in the air and leaves you in a bush. You stay dead for another hour, just in case.",
            "mild_failure": "The heron gives you a test nibble, decides you taste of pond and wanders off. You have a sore leg and strong opinions about herons.",
            "failure": "The heron likes its frogs well-aged.",
            "critical_failure": "The heron carries you halfway to its nest before dropping you in a car park. You're alive, flat and covered in gravel.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Played dead in front of a heron. The heron did not mind",
        },
        {
            "label": "Fight the heron",
            "description": "You've got this. Somehow.",
            "critical_success": "You lick it in the eye, croak a battle cry and kick it in the knee. The heron flees, and the whole pond now calls you 'the Beast'.",
            "success": "You leap up and lick it right in the eye. It is so disgusted it flies to another county.",
            "mild_success": "You lick it in the eye and it leaves, but it takes your favourite lily pad on the way out. Victory, of a sort.",
            "mild_failure": "You leap and miss, it pecks and misses, and you stare at each other until it gets bored. You hop away bruised and breathing hard.",
            "failure": "You leap up. The heron opens its beak. This was always going to happen.",
            "critical_failure": "The heron catches you mid-leap and flies off, then drops you from a great height into a paddling pool. You're alive. Barely. And chlorinated.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Bravely took on a heron. The heron won",
        },
        {
            "label": "Croak for the pond",
            "description": "The frogs owe you one.",
            "conditions": {"rep": {"frogs": {"min": 3}}},
            "critical_success": "Two hundred frogs surface at once and stare. The heron has never been so embarrassed, and becomes a vegetarian.",
            "success": "The pond answers. The heron can't eat in front of an audience, and leaves.",
            "mild_success": "A few frogs turn up. It's enough to put the heron off its stroke.",
            "mild_failure": "The frogs cheer you on from a very safe distance.",
            "failure": "The frogs are at choir practice. The heron gives you a peck before getting bored.",
            "critical_failure": "Your croak sounds exactly like a dinner bell to a heron. It takes a leg's worth of convincing to leave.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-L"},
        },
        {
            "label": "Call the boot frogs",
            "description": "They owe you a pair of wellies.",
            "critical_success": "Half a campsite's worth of frogs arrives by wellington. The heron leaves the county.",
            "success": "They turn up with tiny signs saying NO HERONS. It gives in.",
            "mild_success": "One turns up. It's enough to distract him.",
            "mild_failure": "They're still negotiating the fee when he pecks you.",
            "failure": "They send their apologies, in writing.",
            "critical_failure": "They remember that they never liked you much.",
            "conditions": {
                "happened": [
                    {
                        "event": "camp_frogs_in_wellies",
                        "option": "wear_sandals",
                        "outcome": "win",
                    },
                ],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
    ],
}
