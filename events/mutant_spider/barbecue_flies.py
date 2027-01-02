# The Barbecue
# A family barbecue, a lot of flies, and a brand-new appetite.

EVENT = {
    "id": "spider_barbecue_flies",
    "conditions": {"flags": ["spider_powers"]},
    "title": "The Barbecue",
    "description": (
        "It is a sunny afternoon and your auntie runs the barbecue as if she is leading an army. The sausages are burnt. The burgers are burnt. Even the salad is somehow burnt.\n\nBut the flies. Fat, buzzing, tasty-looking flies. Your mouth is watering. This is new."
    ),
    "options": [
        {
            "label": "Eat a burnt sausage instead",
            "description": "Be normal. Be polite. Chew.",
            "critical_success": "You eat three sausages and say such kind things about your auntie's cooking that she cries. The flies leave, disgusted.",
            "success": "The sausage is charcoal, but you manage. Auntie is proud of you.",
            "mild_success": "You eat it, slowly, while staring at a bluebottle the whole time. Your cousin notices but says nothing.",
            "mild_failure": "Halfway through the sausage, your tongue flicks out and gets a fly. Only one very old guest saw.",
            "failure": "You spit the sausage out and catch three flies on the way. Everyone saw.",
            "critical_failure": "You eat the sausage, then a fly, then a wasp, then the wasp's friends. You spend the evening in hospital with a very puffy face.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"social": "+S", "happiness": "+XS"},
            "failure_effects": {"social": "-M"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Web up the flies for later",
            "description": "Subtle. Quiet. A little snack in the hedge.",
            "critical_success": "You build a beautiful web in the hedge, catch every fly in the garden and your auntie thanks you for getting rid of them.",
            "success": "A quiet web, and plenty of food stored. There are no flies at the barbecue and you have a snack for later.",
            "mild_success": "You catch the flies but also the tablecloth. Lunch is served on the lawn.",
            "mild_failure": "Your uncle walks straight into the web and thinks he's been attacked by a ghost.",
            "failure": "The web catches the dog. The dog is not happy. The dog is still stuck.",
            "critical_failure": "The web catches the barbecue, which catches fire, which catches the shed. The fire brigade has a lovely afternoon and you have a shed to pay for.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-M", "money": "-S"},
            "money_lost": {"critical_failure": -230},
        },
        {
            "label": "Snap them out of the air",
            "description": "You're hungry. Embrace it.",
            "critical_success": "You catch every fly in the garden in a blur. Your little cousins think you're a superhero, and nobody believes them.",
            "success": "Snap, snap, snap. Delicious. Nobody quite saw what happened.",
            "mild_success": "You eat well, but your auntie thinks you're yawning a lot. She sends you to bed early.",
            "mild_failure": "You lunge for a fly and headbutt the gazebo. It collapses onto the trifle.",
            "failure": "The whole family watches you catch a fly with your tongue. The silence is deafening.",
            "critical_failure": "You lunge at a fly, miss, fall over the fence and land in next door's pond. The fly watches you sink.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"happiness": "+L", "health": "+S"},
            "failure_effects": {"social": "-L", "health": -15},
        },
        {
            "label": "Say you feel ill and go home",
            "description": "Run before you do something you'll regret.",
            "critical_success": "Your auntie wraps you up three plates to take home. None of it is burnt. A miracle.",
            "success": "A quiet evening at home, away from temptation. Good call.",
            "mild_success": "You escape, but now the family thinks you're seriously ill. They ring every hour.",
            "mild_failure": "On the way out you tread on the dog, knock over the ketchup and say goodbye to the wrong auntie.",
            "failure": "Your auntie is deeply offended. She won't speak to you until next Christmas.",
            "critical_failure": "Your auntie follows you home with a thermometer, a casserole and her suitcase. She's staying until you're better.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_parliament",
                                "option": "give_a_speech_on_spider_rights",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A quiet evening at home, where the spiders, true to their word, have stayed out of your shoes.",
                    "failure": "Your auntie is deeply offended, and the Spider Parliament sends a note asking why you didn't bring back any flies.",
                }
            ],
        },
        {
            "label": "Call your spider servants",
            "key": "call_on_your_subjects",
            "description": "Being in charge has its benefits.",
            "critical_success": "An honour guard of spiders clears every fly and lays the table in silk. Auntie asks if they do weddings.",
            "success": "Your subjects see off the flies with great discipline. Lovely afternoon.",
            "mild_success": "Only the spare spiders turn up, but they try.",
            "mild_failure": "They come for the flies and stay for the potato salad.",
            "failure": "The whole kingdom turns out. Guests leave.",
            "critical_failure": "They web Auntie to her tongs. Nobody has ever been so cross.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conditions": {
                "happened": [
                    {"event": "spider_parliament", "option": "accept_the_crown", "outcome": "win"}
                ],
                "not_happened": [
                    {"event": "spider_matters_of_state", "option": "abdicate", "outcome": "win"}
                ],
            },
        },
    ],
}
