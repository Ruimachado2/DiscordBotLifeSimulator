# The Haunted House That's Actually Haunted

EVENT = {
    "id": "season_spooky_haunted_attraction",
    "season": "spooky",
    "weight": 2,
    "title": "Actually Haunted",
    "description": (
        "It's October, and a Halloween haunted house attraction has "
        "popped up on the edge of town. Tickets are cheap. The actors are "
        "very convincing.\n\n"
        "Too convincing. One of them just walked through a wall, and the "
        "staff look genuinely terrified. The exit sign now reads "
        "'STAY FOREVER'."
    ),
    "options": [
        {
            "label": "Walk through bravely",
            "description": "It's just make-up and fog machines. Probably.",
            "critical_success": "You stride through every room without blinking. The ghosts are so impressed they line up and bow as you leave. You feel invincible all month.",
            "success": "You make it through every corridor, wobbly but upright. Outside, you laugh so hard you cry. Best Halloween night in years.",
            "mild_success": "You get through the house, though you scream at a coat stand twice. Nobody needs to know. You still had a great time.",
            "mild_failure": "Halfway through, a cold hand taps your shoulder. You run the rest of the way out, leaving a shoe behind. The shoe is now haunted.",
            "failure": "A ghost whispers your full name in your ear. You sprint out through the entrance, the wrong way, and sleep with the lights on for a week.",
            "critical_failure": "You get lost in the haunted maze for six hours. When you finally escape, your hair has a white streak in it and you can't hear the word 'boo' without fainting.",
            "text_variants": [
                {
                    "conditions": {"flags": ["haunted"]},
                    "success": "You bring your own ghost. The two of them argue about the best way to haunt and you stroll through without a worry.",
                    "mild_failure": "Your ghost heckles the actors the whole way round. You are asked to control it.",
                    "failure": "Your ghost and theirs both whisper your full name, one in each ear. You sprint out through the entrance.",
                },
            ],
            "checks": {"stress": -1, "health": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+L"},
            "critical_success_sets": {"flags": ["mood_pumped"]},
            "money_lost": {"mild_failure": "-XS"},
        },
        {
            "label": "Make friends with the ghost",
            "description": "It's probably lonely. It's been dead since 1893.",
            "critical_success": "The ghost, Bartholomew, is delighted to finally have a friend. They tell you where a long-lost treasure is buried under the car park. You dig it up that night.",
            "success": "The ghost is charming, if a little cold to sit next to. You chat about the old days and promise to visit every October. You've made a very unusual friend.",
            "mild_success": "The ghost is friendly but only talks about the 1890s price of bread. You listen politely. It seems to help.",
            "mild_failure": "The ghost is friendly, but it follows you home and rearranges your cutlery every night. It's sweet. It's also exhausting.",
            "failure": "The ghost takes your friendliness as an invitation to move in. It now haunts your bathroom and sings Victorian songs at 3am.",
            "critical_failure": "The ghost is so happy to have a friend that it possesses you for a day out. You wake up in a museum, wearing a top hat, having lectured a school trip about trams.",
            "text_variants": [
                {
                    "conditions": {"flags": ["manor_ghost_friend"]},
                    "success": "The ghost knows the one from your manor. You swap news, and promise to pass on a message about a gravy boat.",
                    "critical_success": "'You're THAT one!' says the ghost. Word has got round from the manor. You get the grand tour and a free toffee apple.",
                    "failure": "The ghost has heard from your manor's ghost that you keep a lovely house. It moves in.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "critical_success_effects": {"money": 300},
            "critical_failure_effects": {"stress": "=100"},
        },
        {
            "label": "Sell the ghost tours yourself",
            "description": "A real ghost? That's a business opportunity.",
            "critical_success": "Your 'Authentic Haunting Experience' sells out every night of October. The ghost takes a cut in candles and is thrilled with the arrangement.",
            "success": "You set up a little ticket stall outside and the queues stretch round the block. The ghost puts on a great show. You make a tidy profit.",
            "mild_success": "You sell a handful of tickets before the real attraction's owner notices. You split the money and leave as sort of friends and sort of enemies.",
            "mild_failure": "The ghost refuses to perform for paying customers. You spend the evening making 'woo' noises behind a curtain yourself.",
            "failure": "Your customers demand refunds when the ghost turns out to be shy. One of them throws a pumpkin at you. It is a big pumpkin.",
            "money_lost": {"critical_failure": -150},
            "critical_failure": "The ghost is furious at being used to make money and haunts your wallet. Every coin you touch turns ice cold. Your customers take you to court for 'chills'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"money": "-M", "social": "-S"},
        },
        {
            "label": "Stay home with sweets",
            "description": "Haunted houses are for very brave people.",
            "critical_success": "You spend the night in a cosy blanket nest with sweets and a spooky film. It's so relaxing you fall asleep smiling before the scary bit.",
            "success": "You hand out sweets to trick-or-treaters and eat every third one yourself. A perfect, peaceful Halloween.",
            "mild_success": "It's a nice quiet night in, though you do jump every time a leaf hits the window.",
            "mild_failure": "Your friends text you photos from the haunted house all night. They're having the best time. You are eating raisins.",
            "failure": "You run out of sweets by 7pm. A group of very small vampires egg your front door as a warning.",
            "critical_failure": "You stay home to avoid ghosts. A ghost from the attraction gets bored and comes to visit you instead. It eats all your sweets, somehow.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Bring a few of the household bats",
            "key": "member_borrow_the_household_bats",
            "description": "They could do with a night out.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "The bats steal the show. The owner pays you handsomely to bring them back, and the ghost asks for autographs.",
            "success": "Forty bats swoop on cue. Even the ghost screams. A marvellous night.",
            "mild_success": "Most of them hang in the gift shop looking bored, but two put on a lovely show.",
            "mild_failure": "They find the toffee apples and won't do anything at all.",
            "failure": "One gets in your hood and stays there for the whole tour, shrieking.",
            "critical_failure": "They don't come home. You spend until dawn calling up trees, and Lady Sallow is not amused.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
