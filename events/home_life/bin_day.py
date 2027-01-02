# Bin Day

EVENT = {
    "id": "home_bin_day",
    "title": "Bin Day",
    "description": (
        "You've missed bin day for the third week running. The bins have "
        "had enough.\n\n"
        "This morning, they've wheeled themselves to the end of the drive "
        "and are standing in a row with their lids open. One of them has "
        "written 'TAKE US' on its side in ketchup. You can hear the lorry "
        "pulling away."
    ),
    "options": [
        {
            "label": "Chase the lorry",
            "description": "In your dressing gown. Bins in tow.",
            "critical_success": "You catch the lorry in one heroic sprint. The binmen cheer, give you a high-vis jacket and make you an honorary member of the crew.",
            "success": "You catch the lorry at the corner. The binmen take your bins and give you a thumbs up.",
            "mild_success": "You catch the lorry, but only one bin gets emptied. The other one is sulking at the bus stop.",
            "mild_failure": "You run the wrong way and end up three streets away in a dressing gown, holding a wheelie bin.",
            "failure": "You trip over your own dressing gown cord and end up face-first in your own recycling.",
            "critical_failure": "You chase the bin lorry and get collected with the recycling.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "fitness": "+M", "stress": "-M"},
            "failure_effects": {"health": -25},
            "deadly": "Chased the bin lorry and got collected with the recycling",
        },
        {
            "label": "Talk to the bins",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_bin_tribunal",
                            },
                        ],
                    },
                    "mild_success": "The bins have heard about your tribunal. They shuffle back, but they're watching your timing.",
                    "success": "The bins know you've stood trial for them. They close their lids out of respect and roll home.",
                    "failure": "The bins have read the tribunal minutes. They call a meeting with all the bins on the street and vote against you.",
                },
            ],
            "description": "Apologise. Make them feel heard.",
            "critical_success": "The bins forgive you. That Tuesday they wheel themselves out, exactly on time, and one of them waves.",
            "success": "The bins accept your apology and go back to the side of the house, lids closed respectfully.",
            "mild_success": "One bin forgives you. The recycling bin is still angry and rattles its lid at you.",
            "mild_failure": "The bins listen, then roll over your foot on purpose.",
            "failure": "The bins call a meeting with all the bins on the street. They vote against you.",
            "critical_failure": "The neighbours see you having a deep conversation with your bins and call the council.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"], "flags": ["item_car"]},
                    "success": "You drive the lot to the tip and reverse up to the big skips first go. Oddly satisfying.",
                    "failure": "You reverse up to the skip a bit firmly and a bag splits in the boot. You can never sell that car now.",
                }
            ],
            "label": "Take it to the tip yourself",
            "description": "Load up a wheelbarrow. Hold your nose.",
            "critical_success": "The tip is wonderful. You find a free armchair, a perfectly good lamp and a new sense of purpose.",
            "success": "You get it all to the tip. It's oddly satisfying throwing things into the big skips.",
            "mild_success": "You get most of it there. You smell of bins for a month.",
            "mild_failure": "You get to the tip, but it's closed for 'staff training'. You walk home with the bins.",
            "failure": "A bag splits all over your shoes. You can never wear them again.",
            "critical_failure": "You throw your house keys into the skip with the rubbish. You pay for a locksmith while a man in a high-vis vest laughs for a long time.",
            "critical_failure_effects": {"stress": 25},
            "money_lost": {"critical_failure": -80},
            "checks": {"fitness": 1},
            "effects": {"money": "-XS", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Let the bins fend for themselves",
            "description": "They're clearly capable.",
            "critical_success": "The bins take themselves to the tip, empty themselves and come home clean. You have the best bins on the street.",
            "success": "The bins sort it out. You don't ask how. They come back the next day, empty.",
            "mild_success": "The bins come back, but one has a new sticker from a festival. It won't say where it's been.",
            "mild_failure": "The bins don't come back. You see them at the end of the road, hanging around with the bus shelter.",
            "failure": "The foxes find the bins first. There is rubbish all over the garden.",
            "critical_failure": "The bins run away to get married to next door's bins. Now you have no bins and a lot of rubbish.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Share the load along the street",
            "description": "You know whose bins have room.",
            "conditions": {"flags": ["known_shifty"]},
            "critical_success": "Every bag finds a home before breakfast, and you find a fiver in the last bin.",
            "success": "Not a soul sees. Your bins settle down, content.",
            "mild_success": "You manage half of it before a light comes on.",
            "mild_failure": "A curtain twitches. You walk your bags home again.",
            "failure": "Caught with a bag in mid-air. They were expecting it of you.",
            "critical_failure": "Your own name is on the envelopes in all of them.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+XS"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Ring Mayor {mayor} at home",
            "description": "He did say any time.",
            "conditions": {"flags": ["new_mayor"]},
            "critical_success": "He comes himself, in the chain, and takes all of it away, then leaves you a bin of your own in gold paint.",
            "success": "A special lorry arrives within the hour.",
            "mild_success": "They take half.",
            "mild_failure": "He says Tuesday.",
            "failure": "He says he meant any office hour.",
            "critical_failure": "He sends an officer to inspect your bins, at length.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
            "standing": {"success": {"council": "+1"}, "critical_failure": {"council": "-2"}},
        },
    ],
}
