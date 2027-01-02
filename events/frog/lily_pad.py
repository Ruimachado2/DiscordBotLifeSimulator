# Life on the Lily Pad

EVENT = {
    "id": "frog_lily_pad",
    "forms": ["frog"],
    "title": "Life on the Lily Pad",
    "description": (
        "Another day as a frog. The pond is calm. The sun is warm. A "
        "dragonfly hums past, looking delicious, which is a thought you "
        "never expected to have.\n\n"
        "A duck is eyeing your lily pad. It's a very good lily pad."
    ),
    "options": [
        {
            "label": "Catch the dragonfly",
            "description": "Tongue out. Aim true.",
            "critical_success": "You catch the dragonfly, then two more as your tongue swings back. The other frogs stare in amazement. You burp, and it echoes across the pond.",
            "success": "Perfect shot. It's crunchy, and you're horrified by how much you enjoyed it.",
            "mild_success": "You catch half a dragonfly. It's crunchy, but the other half flies off looking extremely annoyed with you.",
            "mild_failure": "You miss and your tongue lands in the pond. You get a mouthful of pondweed and a long look from a nearby newt.",
            "failure": "You miss and your tongue sticks to the duck. Neither of you enjoys the next ten minutes.",
            "critical_failure": "You miss, your tongue wraps round a reed and catapults you into the duck. The startled duck sits on you for an hour.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Defend the lily pad",
            "description": "This is your home. Hold your ground.",
            "critical_success": "You puff up so large that the duck flees, the goldfish bow and a passing child declares you 'the biggest frog in the world'. Long may you reign.",
            "success": "You puff yourself up to twice your size and croak menacingly. The duck backs off. You are king of the pond.",
            "mild_success": "The duck backs off, but takes half the lily pad with it. You rule a slightly smaller kingdom, with dignity.",
            "mild_failure": "The duck nudges you off the lily pad with its beak. You land in the water with a small plop and a small bruise.",
            "failure": "The duck sits on you. Not aggressively. It just didn't see you.",
            "critical_failure": "You puff yourself up so much that you float off like a balloon. The duck catches you, sits on you, and lays an egg on your head.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Sunbathe all day",
            "description": "Frogs don't have jobs. Enjoy it.",
            "critical_success": "A perfect day of sun. You turn a lovely shade of green, and a dragonfly lands right on your nose so you don't even have to move to eat it.",
            "success": "The most relaxing day you've had in years. No emails, no rent, just warm stone.",
            "mild_success": "A lovely day, but a cloud keeps stopping over your stone. You spend the afternoon hopping after the warm bits.",
            "mild_failure": "You doze off and wake up a little dry and sticky. You have to sit in a puddle for an hour to feel like yourself again.",
            "failure": "You fall asleep and dry out a bit. You're slightly crispy at the edges.",
            "critical_failure": "You fall asleep, dry out completely and get blown off the stone like an empty crisp packet. You land, crackling, in the duck's nest, and the duck has been looking for a snack.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "frog_pond_choir",
                                "option": "sing_your_heart_out",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Young frogs bring you a damp leaf for a parasol, you being the soloist everyone's still talking about.",
                    "failure": "Fans of your solo wake you every few minutes for an encore, and you dry out waiting for them to leave.",
                }
            ],
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "deadly": "Blown away like a crisp packet",
        },
        {
            "label": "Make friends with the other frogs",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "frog_the_kiss", "outcome": "win"}],
                    },
                    "success": "'Back again?' says the Tuesday support group. They've kept your lily-shaped chair. Someone brings flies.",
                    "failure": "The support group have voted: once is bad luck, twice is carelessness. They stare at you. Ribbit.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_frogs_in_wellies",
                                "option": "negotiate_terms",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Word of the Treaty of the Left Boot has reached the pond. They make room and someone brings flies.",
                },
            ],
            "description": "They might know how to turn back.",
            "critical_success": "The other frogs are former humans, and one used to be a chef. The support group now has catering, a newsletter and a Tuesday disco.",
            "success": "The other frogs are mostly former humans. They have a support group on Tuesdays. Someone brings flies.",
            "mild_success": "One frog is a former human, but they were an accountant and would like to talk about it. At length. In croaks.",
            "mild_failure": "The other frogs let you sit with them, but every time you croak they hop one lily pad further away.",
            "failure": "The other frogs are just frogs. They stare at you. Ribbit.",
            "critical_failure": "You try to shake hands and shove the oldest frog into the water. The whole pond turns its back on you, and a newt starts a rumour.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Show the duck your credentials",
            "key": "member_pull_rank",
            "description": "You're still the Ambassador, whatever your size.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "The duck is so impressed that it stands guard over your lily pad all afternoon.",
            "success": "The duck knows an ambassador when it sees one, and moves along.",
            "mild_success": "The duck moves along, slowly, to make a point.",
            "mild_failure": "The duck wants an ambassador of its own, and won't go until you've written to somebody.",
            "failure": "Ducks have no agreement with the Pond. You learn this from underneath.",
            "critical_failure": "The duck eats your credentials and you're left arguing with its tail.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
