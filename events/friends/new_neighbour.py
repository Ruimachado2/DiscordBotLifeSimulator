# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_new_neighbour [friends/after_friend_new_neighbour.py]: keep_yourself_to_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# The New Neighbour

EVENT = {
    "id": "friend_new_neighbour",
    "faction": "neighbours",
    "conditions": {"flags": ["-best_friend"]},
    "title": "The New Neighbour",
    "description": (
        "Someone new has moved in next door. Their removal van contained "
        "forty boxes, a canoe and a life-sized cardboard cut-out of a "
        "famous chef.\n\n"
        "They wave at you over the fence. They seem nice. Slightly odd, "
        "but nice."
    ),
    "options": [
        {
            "label": "Bring round a welcome cake",
            "description": "What good neighbours always do.",
            "critical_success": "They love the cake so much they cry. By midnight you've swapped keys, life stories and recipes. You've found a best friend, and a reason to bake.",
            "success": "They invite you in. Three hours and two pots of tea later, you've found a best friend for life.",
            "mild_success": "They love you but not the cake. You become best friends on the strict understanding that they now do all the baking.",
            "mild_failure": "They're mildly allergic to the icing. They sneeze politely through the whole visit, and you leave before the kettle boils.",
            "failure": "They are allergic to everything in the cake. They're very gracious about it from the ambulance.",
            "critical_failure": "They're allergic to the cake, the plate and, it turns out, your jumper. The ambulance crew give you both a stern talk about labelling.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M", "money": "-XS"},
            "sets": {"flags": ["best_friend"]},
        },
        {
            "label": "Ask about the canoe",
            "description": "Nobody has a canoe without a story.",
            "critical_success": "The canoe once crossed the sea to France with a goat in it. By the end of summer you've crossed it again together. Best friends, and very good paddlers.",
            "success": "The story is incredible. The next weekend you're paddling down a river together. Friends forever.",
            "mild_success": "The story is great and you become best friends, but they now insist on canoeing every Sunday at 5 a.m. Rain or shine. Mostly rain.",
            "mild_failure": "The story is about a canoe they found in a skip. It takes forty minutes to tell and has no ending. You smile, nod and go home.",
            "failure": "The story lasts four hours and involves a lot of maps. You escape at midnight.",
            "critical_failure": "They take you out in the canoe to demonstrate. It sinks in the duck pond, and you spend an hour waist-deep in pondweed holding the cardboard chef aloft.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
            "sets": {"flags": ["best_friend"]},
        },
        {
            "label": "Help them unpack",
            "conduct": "kind",
            "description": "Forty boxes won't unpack themselves.",
            "critical_success": "You unpack all forty boxes in an hour and hang the cardboard chef in a flattering spot. They declare you their best friend and hand you a spare key.",
            "success": "You unpack everything, including the cardboard chef. By the end, you're laughing like old friends.",
            "mild_success": "You unpack everything and become best friends, but you put your back out lifting the canoe. They bring you soup for a week, which helps.",
            "mild_failure": "You carry ten boxes into the wrong house. Your other neighbour is very confused, and the new one spends the evening fetching them back without you.",
            "failure": "You drop the box marked 'GRANDMA'S CHINA'. There is a long silence.",
            "critical_failure": "You drop 'GRANDMA'S CHINA', then 'MORE OF GRANDMA'S CHINA', then the cardboard chef. They close the door very gently and never wave again.",
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "health": "-XS"},
            "failure_effects": {"social": "-M", "stress": 15},
            "sets": {"flags": ["best_friend"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_sorry_we_missed_you",
                                "option": "lie_in_wait",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Box nine turns out to be a parcel of yours that went missing, with no card to say where it was. You're laughing like old friends by teatime.",
                },
            ],
            "critical_failure_effects": {"social": -20, "happiness": -20},
        },
        {
            "label": "Keep yourself to yourself",
            "description": "A polite wave is plenty.",
            "critical_success": "Your waves become so perfectly timed that it's like a dance. People come from three streets away to watch the two of you nod at each other.",
            "success": "You wave in a friendly way for years. It's a perfectly good arrangement.",
            "mild_success": "You exchange polite waves, though they always seem to want a chat. You perfect a wave that also says 'sorry, can't stop'.",
            "mild_failure": "Your polite wave is taken as an invitation, and they turn up with a canoe paddle and a bottle of something. You hide behind the sofa.",
            "failure": "They wave so enthusiastically every single morning that you start leaving through the back door.",
            "critical_failure": "They mistake your polite wave for a cry for help and call the fire brigade. You are rescued from your own front garden, in your dressing gown.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
