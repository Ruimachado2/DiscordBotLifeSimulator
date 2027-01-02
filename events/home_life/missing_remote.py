# The Great Remote Hunt

EVENT = {
    "id": "home_missing_remote",
    "title": "The Great Remote Hunt",
    "description": "The TV remote has vanished. You have looked everywhere it could be, and then everywhere it couldn't. The telly is stuck on a shopping channel selling a very confident mop.\n\nThe buttons on the telly itself fell off in 2017. The mop is looking you in the eye.",
    "options": [
        {
            "label": "Search methodically",
            "description": "Room by room, cushion by cushion.",
            "critical_failure": "You lift the sofa and find a world beneath it: crumbs, coins and a very old biscuit. The remote is not there. You are stabbed by a sneaky crayon.",
            "failure": "You search for an hour and find the remote's batteries, but not the remote. Somehow it feels worse.",
            "mild_failure": "You find nine remotes for devices you no longer own. The right one is not among them.",
            "mild_success": "You find the remote wedged inside the sofa. The mop is still going, and you quietly nod to it in respect.",
            "success": "You find it in under ten minutes, inside the biscuit tin. You don't ask why.",
            "critical_success": "You find the remote, three pens, a pair of glasses someone has been looking for since spring, and a fiver. Legendary.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "stress": "-S", "happiness": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Use the telly's own buttons",
            "description": "Which fell off in 2017. A job for a fork.",
            "critical_failure": "You jab the fork in too hard and the telly turns on the loud shopping channel at full volume, then off, then on again at the worst moment.",
            "failure": "The fork bends, the telly beeps and you end up on a channel that only shows a man calmly knitting.",
            "mild_failure": "You get the telly to change channel, but you can't get back. Welcome to the weather forecast for the Isle of Man.",
            "mild_success": "After some fiddling you find a channel you like. It is a documentary about bridges. You watch it all.",
            "success": "You change channel with surgical precision. The fork becomes your new favourite thing in the house.",
            "critical_success": "You change the channel, the volume and the brightness with one expert flick of the fork. You are now the household's chosen one.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "{pet} is moved off the sofa and there it is, warm. Applause. Biscuits. {pet} is not sorry at all.",
                    "failure": "The search party finds nothing. {pet} watches the whole thing without getting up, which is suspicious.",
                },
                {
                    # The household is one person.
                    "conditions": {
                        "living": "own_place",
                        "partner": "single",
                        "children": {"max": 0},
                    },
                    "critical_failure": "The household is you. You blame yourself, dig up an old argument with yourself and the remote is still missing. The mop continues to sell.",
                    "failure": "A search party of one finds nothing and ends in a debate about who last sat on the good cushion. It was you.",
                    "mild_failure": "You find a remote, but it's the wrong remote, and there's nobody to blame.",
                    "mild_success": "You ask the empty room, firmly, and the remote turns up in a plant pot. You don't ask yourself how.",
                    "success": "You ask out loud, feel silly, look down and there it is under the telly. Applause, by you. Biscuits, also you.",
                    "critical_success": "The remote is found, and so are the good scissors, missing for years. You have a takeaway to celebrate, and nobody steals your chips.",
                },
            ],
            "label": "Ask the household to help",
            "description": "Many hands. Much blame.",
            "critical_failure": "Everyone blames everyone else, a long-buried argument is dug up and the remote is still missing. The mop continues to sell.",
            "failure": "The search party finds nothing and ends in a debate about who last sat on the good cushion.",
            "mild_failure": "The household finds the remote, but it's the wrong remote. A new debate begins, quietly and with snacks.",
            "mild_success": "Between you all, the remote turns up in a plant pot. Nobody asks how. Everyone is happy.",
            "success": "Whoever is shortest spots it under the telly. Applause. Biscuits. A gentle sense of teamwork fills the room.",
            "critical_success": "The remote is found, and so are the good scissors, missing since the last big argument. The household celebrates with takeaway.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Buy the mop",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "home_missing_remote", "option": "buy_the_mop"}]
                    },
                    "success": "Another mop. The first one seemed lonely. You now tell visitors about both.",
                    "mild_success": "You buy the mop again. It's the same mop. You have two, and they won't stand near each other.",
                    "failure": "You buy a second mop from the same shouting man. He remembers your name.",
                },
            ],
            "description": "If you can't beat it, join it.",
            "critical_failure": "The mop arrives and turns out to be a wet cloth on a stick. You also discover you have signed up to receive a mop every month.",
            "failure": "The mop is fine, but you spent a whole evening watching a man shout about its 'amazing soaking power'.",
            "mild_failure": "The mop cleans the kitchen floor quite well, but nothing amazing. You feel a bit silly but a bit clean.",
            "mild_success": "The mop does what it says. The kitchen floor gleams, and you spend the evening admiring your reflection in it.",
            "success": "The mop is brilliant. You find yourself telling visitors about it. They quietly back away, but they can't deny the floor.",
            "critical_success": "The mop is so good you buy another for a friend, and they send you a thank-you card in the form of the remote, which you suddenly remember lending them.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_lost": {
                "critical_failure": "-S",
                "failure": "-S",
                "mild_failure": "-S",
                "mild_success": "-S",
                "success": "-S",
                "critical_success": "-S",
            },
        },
    ],
}
