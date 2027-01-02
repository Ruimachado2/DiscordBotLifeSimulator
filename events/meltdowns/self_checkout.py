# A meltdown: the self-checkout is the last straw.

EVENT = {
    "id": "meltdown_self_checkout",
    "title": "Unexpected Item in the Bagging Area",
    "description": (
        "MELTDOWN. It's been a long week. A long, long week. And now the self-checkout "
        "has said 'unexpected item in the bagging area' for the ninth time. There is no "
        "unexpected item. There has never been an unexpected item.\n\n"
        "Something inside you goes 'ping'."
    ),
    "meltdown": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Fight the machine",
            "description": "Man versus machine. Person versus till.",
            "critical_success": "You shout 'THERE IS NO ITEM' so powerfully that the machine reboots and pays you £5. The queue cheers. You feel incredible.",
            "success": "You fight the bagging area until it gives up. It lets you pay. The shop gives you a free coffee to calm down, and it works. The machines will remember this.",
            "mild_success": "You win, sort of. The machine accepts your shopping but will not give you your receipt.",
            "mild_failure": "You argue with the machine until a member of staff gently leads you away from it by the elbow.",
            "failure": "You kick the machine. It doesn't notice. Your toe does. You leave without your shopping, limping and furious.",
            "critical_failure": "You climb onto the bagging area to prove there's nothing there. Security takes a photo for the 'banned' wall.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-M"},
            "sets": {"rep": {"appliances": "-1"}},
            "money_gained": {"critical_success": 5},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "bus_ticket_machine_sulk", "option": "give_it_a_firm_thump"}
                        ]
                    },
                    "failure": "It has heard about the ticket machine. You kick it, hurt your toe and leave without your shopping, limping and furious.",
                },
            ],
        },
        {
            "label": "Scream into the frozen peas",
            "description": "They're cold. They understand.",
            "critical_success": "You open the freezer, scream into the peas for a full minute and close it again. You feel brand new. A stranger gives you a thumbs up.",
            "success": "A long, cold scream into the peas. Nobody notices. The stress leaves your body like steam.",
            "mild_success": "You scream into the peas. It helps, but someone was reaching for the sweetcorn at the time.",
            "mild_failure": "The peas are the wrong kind of cold. You scream anyway and get frost on your eyebrows.",
            "failure": "The freezer door swings shut on your head in the middle of your scream. The shop speakers ask for 'a clean-up in frozen'.",
            "critical_failure": "Your scream is broadcast over the shop's speakers. It is now the shop's fire alarm test sound.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "in_strange_mood",
                        ],
                    },
                    "success": "A long, cold scream into the peas. You come out calm, holding a bag of them and a very good idea.",
                    "mild_success": "You scream, then spend ten minutes arranging the peas into the shape from your drawings.",
                    "failure": "In the middle of your scream you try to take the freezer door home, for the work. The shop speakers ask for a manager.",
                },
            ],
        },
        {
            "label": "Abandon the trolley and leave",
            "description": "Walk away. Just walk.",
            "critical_success": "You walk out of the shop, keep walking and end up at the seaside. You sit on the beach until sunset. Best decision you've made all year.",
            "success": "You leave everything behind and go for a long walk. By the time you get home you feel human again.",
            "mild_success": "You leave the shop calmly. Then you realise your keys are in the trolley. You go back in, calmly.",
            "mild_failure": "You storm out, but the automatic doors don't open fast enough. You walk into them. Twice.",
            "failure": "You storm out with your shopping still in your hands. The alarms go off. A long conversation follows.",
            "critical_failure": "You storm out, the alarms go off, and you run. You are caught by a pensioner on a mobility scooter.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"stress": "-M", "fitness": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
        },
        {
            "label": "Make a speech to the queue",
            "description": "Someone has to say it.",
            "critical_success": "Your speech about self-checkouts brings the whole queue together. They chant your name. A staffed till opens just for you.",
            "success": "Your passionate speech gets a round of applause. Several people share their own bagging-area horror stories. You feel heard.",
            "mild_success": "The queue nods along, mostly. One man says 'here here' in the wrong place.",
            "mild_failure": "Halfway through your speech you burst into tears. A kind stranger gives you a tissue and a mint.",
            "failure": "Nobody listens. Someone films it. By the evening it's online as 'checkout meltdown, part 1'.",
            "critical_failure": "Your speech goes viral. People make remixes. Someone you went to school with sees it and calls to ask if you're eating properly.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "critical_failure_sets": {"flags": ["mood_humiliated", "mood_viral"]},
        },
        {
            "label": "Take the cushion your best friend hands you",
            "description": "They know exactly which one.",
            "critical_failure": "You throw the cushion, and the friend's feelings with it.",
            "failure": "You scream into it and it splits.",
            "mild_failure": "It's the wrong cushion. They're very sorry.",
            "mild_success": "You shout into it until it passes.",
            "success": "Right cushion, right moment. They don't even ask.",
            "critical_success": "You both end up laughing on the floor of aisle four.",
            "conditions": {
                "flags": ["best_friend"],
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-L",
                "social": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
        },
    ],
}
