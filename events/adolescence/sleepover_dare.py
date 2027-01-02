# The Sleepover Dare

EVENT = {
    "id": "rebel_sleepover_dare",
    "stages": ["teen"],
    "title": "The Sleepover Dare",
    "description": (
        "It's one o'clock in the morning at a sleepover, and the game has "
        "reached Dare. Somebody has just dared you to phone a random number "
        "and sing one whole verse of the national anthem.\n\n"
        "The number is on the pizza box. It is a pizza place. It is, "
        "worryingly, open."
    ),
    "options": [
        {
            "label": "Sing it, with feeling",
            "description": "Go on. Stand up.",
            "critical_success": "The pizza man applauds, offers a free garlic bread and tells you you're 'the best call tonight'. The room goes silent in awe.",
            "success": "The pizza man cheerfully joins in on the last line. Your friends fall about laughing and you are a legend until Monday.",
            "mild_success": "You hit most of the notes and none of the words. The pizza man says 'Lovely, thanks' and hangs up.",
            "mild_failure": "You sing out of tune on the second line and the pizza man says 'Are you all right, love?' and sounds worried.",
            "failure": "He puts you on loudspeaker for the whole kitchen. You are sung back to, and it's better than you were.",
            "critical_failure": "The pizza man is somebody's dad. He is also, it turns out, one of the people at the sleepover.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "rebel_garage_band"}],
                        "not_happened": [
                            {"event": "rebel_garage_band", "option": "cancel_the_gig"}
                        ],
                    },
                    "success": "All that band practice pays off. The pizza man cheerfully joins in on the last line and asks when you're next playing.",
                    "mild_success": "You sing it as loud as your band plays. The pizza man holds the phone away and claps from a distance.",
                    "failure": "The pizza man says he was at your village hall gig. He puts you on loudspeaker for the whole kitchen.",
                }
            ],
        },
        {
            "label": "Do the dare, but in a silly voice",
            "description": "Safety in disguise.",
            "critical_success": "Your silly voice is so convincing the pizza man asks for your autograph. Nobody knows what to call that, so they call it art.",
            "success": "A deep, gravelly voice with a faint Scottish accent. The room is in tears and the pizza man is concerned and amused.",
            "mild_success": "You sound more like you have a cold than a new voice, but you've done the dare.",
            "mild_failure": "The voice slips halfway through into your actual one, then back out, then somewhere else.",
            "failure": "The pizza man recognises the voice as a local child. He names you. He is correct.",
            "critical_failure": "He calls your mum. The silly voice does not stop her understanding the situation.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Take the punishment instead",
            "key": "take_the_forfeit_instead",
            "description": "Eat a spoonful of mustard.",
            "critical_success": "You finish the spoon without blinking. The room declares it the bravest thing ever done in a kitchen.",
            "success": "You eat it, you cry a bit and the room lets you off the next dare as a hero.",
            "mild_success": "You manage the spoon, but your eyes water for several minutes.",
            "mild_failure": "You take a very small spoon, and everyone says that doesn't really count.",
            "failure": "The mustard was a different mustard than anyone thought. You are in the bathroom for a long time.",
            "critical_failure": "It was hot English mustard. You never see the end of the night.",
            "checks": {"health": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "social": "-XS"},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Fall asleep, suddenly",
            "description": "The oldest trick.",
            "critical_success": "You fake it so well that the others tuck you in, turn the lights off and whisper 'Ahh' on their way out. You are very pleased.",
            "success": "You nod off with great commitment. Everybody moves on, and you get a decent night of sleep.",
            "mild_success": "Someone draws on your face, but only a small moustache, so it isn't a disaster.",
            "mild_failure": "Everyone knows you're faking it. Your eyelids keep moving and you aren't fooling anyone.",
            "failure": "They pour a cup of lukewarm water on your head. You pretend to wake in a normal way and fail.",
            "critical_failure": "You actually fall asleep and miss the best night of the year, which they tell you about at length for weeks.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
