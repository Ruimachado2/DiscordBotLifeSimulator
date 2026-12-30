# Open Mic on the Pier

EVENT = {
    "id": "sea_pier_talent",
    "title": "Open Mic on the Pier",
    "description": "The end-of-the-pier show has lost its ventriloquist to a bad cold. The manager is looking along the deckchairs for anybody with five minutes of anything.",
    "options": [
        {
            "label": "Tell your best jokes",
            "description": "The clean ones.",
            "critical_success": "They're helpless with laughter, and the manager offers a purse to stay all night.",
            "success": "A warm, rolling laugh and a round of applause.",
            "mild_success": "One joke lands, and it's enough.",
            "mild_failure": "A man explains your punchline back to you.",
            "failure": "Silence, then a gull, which gets the laugh.",
            "critical_failure": "You tell the one about the manager's toupee. He's right beside you.",
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "happiness": "-M",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Do the ventriloquist's act",
            "description": "The dummy is still here.",
            "critical_success": "Your lips never move and the dummy is magnificent. It's the talk of Little Bracing.",
            "success": "It goes surprisingly well for a first go.",
            "mild_success": "You move your lips only on the hard letters.",
            "mild_failure": "The dummy's head comes off.",
            "failure": "The dummy says nothing and neither do you.",
            "critical_failure": "The dummy says something you didn't, and the crowd turns on you.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Juggle three sticks of rock",
            "description": "What could go wrong?",
            "critical_success": "Five sticks, behind the back, and you catch the last in your teeth to roars.",
            "success": "You keep them going for a full minute.",
            "mild_success": "Two are juggled and one is eaten.",
            "mild_failure": "You bonk yourself on the nose.",
            "failure": "One goes through the manager's window.",
            "critical_failure": "All three go in the sea and you nearly follow.",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Hide under the deckchair",
            "description": "You are not in today.",
            "critical_success": "You find a wallet of old notes down there that nobody ever claims.",
            "success": "The manager passes you by and you enjoy the show.",
            "mild_success": "He picks the person next to you, after a long look.",
            "mild_failure": "The deckchair folds up with you in it.",
            "failure": "He finds you and makes you hold the curtain all evening.",
            "critical_failure": "The deckchair traps your fingers and your yelp gets an encore.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
