# The Fringe at Midnight

EVENT = {
    "id": "rebel_fringe_at_midnight",
    "stages": ["teen"],
    "title": "The Fringe at Midnight",
    "description": (
        "It is 11.58 p.m. and you are standing in the bathroom with the good "
        "kitchen scissors. You have decided you need a fringe. School photos "
        "are in the morning, and the mirror says yes.\n\n"
        "The mirror has said yes to some bad things before."
    ),
    "options": [
        {
            "label": "Cut it straight",
            "description": "One brave snip.",
            "critical_success": "It is flawless. You look like a film star and three people ask which salon you went to.",
            "success": "It's even, a bit short, and rather good. People say you look older.",
            "mild_success": "The fringe is a little crooked, but in a way people call 'deliberate'.",
            "mild_failure": "It's two centimetres shorter than planned. Your forehead looks surprised.",
            "failure": "One side is far shorter than the other. You wear a hat for a week.",
            "critical_failure": "You cut the whole thing off at the root. The fringe now exists only as a rumour.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Wake your mum",
            "description": "Ask for proper supervision.",
            "conditions": {"living": "parents"},
            "critical_success": "Your mum is delighted to be asked and does a perfect trim, then makes toast. A rare midnight win.",
            "success": "Your mum sighs, takes the scissors and fixes it neatly.",
            "mild_success": "Your mum trims it with a lot of tutting. It's fine.",
            "mild_failure": "Your mum says it can wait until morning, which is when it is far too late.",
            "failure": "Your mum takes the scissors away and gives you a lecture on scissors.",
            "critical_failure": "Your mum cuts it while half asleep and you get a fringe in the shape of a small cloud.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Pin it back and sleep",
            "description": "Let the idea die.",
            "critical_success": "In the morning you are glad you didn't. Your hair looks lovely and you feel quietly wise.",
            "success": "The urge fades overnight. You get a decent night's sleep for once.",
            "mild_success": "You sleep badly but sensibly. The photo is fine.",
            "mild_failure": "You can't sleep for thinking about the fringe you could have had.",
            "failure": "You oversleep and have to go to the photo with half a hairpin in your hair.",
            "critical_failure": "In your sleep you roll over onto the scissors. The fringe happens anyway.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "stress": "-S"},
        },
        {
            "label": "Do a sideswept one",
            "description": "More forgiving.",
            "critical_success": "Your sideswept fringe is the talk of the photo queue. Three people copy it by lunch.",
            "success": "It sweeps nicely to one side and hides any mistake.",
            "mild_success": "It sweeps, mostly, and tends to sweep into your eyes.",
            "mild_failure": "The sweep goes the wrong way. You spend the day tucking it behind your ear.",
            "failure": "The fringe sticks out to the side like a wing. It stays that way all day.",
            "critical_failure": "It sweeps off at a right angle and a pigeon tries to land on it.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "stress": "+XS"},
        },
    ],
}
