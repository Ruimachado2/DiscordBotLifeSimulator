# Lights in the Sky
# The start of the alien abduction story. Rare, and happens only once.

EVENT = {
    "id": "alien_abduction",
    "sets": {"flags": ["abducted"]},
    "weight": 0.3,
    "once": True,
    "title": "Lights in the Sky",
    "description": (
        "You're walking home late on an empty country road when every "
        "streetlight goes out at once. A low hum fills the air. Above "
        "you, a ring of silent lights hangs in the sky.\n\n"
        "A beam of white light hits the road ten metres ahead, and "
        "it's moving towards you."
    ),
    "options": [
        {
            "label": "Run for it",
            "description": "Into the trees, as fast as you can.",
            "critical_success": "You vanish into the woods like a deer. The beam sweeps past, gives up, and you're home in time to put the kettle on.",
            "success": "You dive into the woods and the beam sweeps past. You don't sleep for days.",
            "mild_success": "You escape the beam but leave a shoe in the road. In the morning it's gone, and the grass is flattened in a perfect circle.",
            "mild_failure": "The beam catches you for a moment. You wake up by the side of the road with your jumper on inside out and a strange metal taste in your mouth.",
            "failure": "The light catches you mid-stride. Everything goes white. You wake up in a field, three hours later.",
            "critical_failure": "The light catches you in the middle of a jump, changes its mind when you are as high as a church tower and lets go. Somebody up there says 'oops'.",
            "deadly": "Dodged a tractor beam and was dropped by it",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"health": "+XS", "stress": "+M"},
        },
        {
            "label": "Try to communicate",
            "description": "Raise your hands and hum a friendly tune.",
            "critical_success": "The lights hum back in harmony. You wake up fluent in advanced maths, and the next field has a thank-you crop circle.",
            "success": "The lights hum back. You wake up in your bed knowing things you shouldn't.",
            "mild_success": "The lights hum back. You wake up knowing the exact weight of the Moon, but you've forgotten your own postcode.",
            "mild_failure": "The lights hum back, but you seem to have said something rude. They leave in a huff and your ears buzz all night.",
            "failure": "Whatever they say, it isn't friendly. Your ears ring for a week.",
            "critical_failure": "Your friendly tune means 'war' in their language. Your teeth pick up their radio for a month.",
            "checks": {"intelligence": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L", "happiness": "+M", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["spider_powers"]},
                    "success": "The lights hum back, then politely ask whether you're always this sticky. You wake up in your bed knowing things you shouldn't.",
                    "failure": "Your new senses translate every word, and none of it is friendly. Your ears ring for a week.",
                }
            ],
        },
        {
            "label": "Film everything",
            "description": "Nobody will believe you without proof.",
            "critical_success": "Your footage is crystal clear. It's on every news channel in the world and a documentary crew moves into your spare room.",
            "success": "Your shaky video goes viral. You're on the evening news!",
            "mild_success": "The video gets attention, though half the comments say it's a drone and the other half argue about your trainers.",
            "mild_failure": "You get three seconds of footage, mostly of your own thumb. One conspiracy forum believes you. Nobody else does.",
            "failure": "The footage is just a blurry white blob. People think you faked it.",
            "critical_failure": "Your phone films nothing but your own screaming face. It goes viral anyway, for all the wrong reasons.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "critical_failure_sets": {"flags": ["mood_humiliated", "mood_viral"]},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_tourists_group_photo"}]},
                    "success": "Your shaky video goes viral. A sharp viewer spots a sun visor in one of the windows, the same as those tourists outside the town hall. You're on the evening news!",
                    "failure": "The footage is a blurry white blob in a sun visor. People think you faked it.",
                }
            ],
        },
        {
            "label": "Pretend it isn't happening",
            "description": "Close your eyes and keep walking.",
            "critical_success": "You open your eyes at your own front door. You sleep like a baby and wake up feeling oddly refreshed.",
            "success": "When you open your eyes, the lights are gone. Was it a dream?",
            "mild_success": "The lights are gone, but so are twenty minutes. Also, your watch is now running backwards.",
            "mild_failure": "You open your eyes in a field with a small bruise on your arm. You decide not to think about it. You think about it constantly.",
            "failure": "You open your eyes on a metal table, surrounded by grey faces.",
            "critical_failure": "You open your eyes in a room full of grey faces taking notes. One of them is reading your diary.",
            "critical_failure_effects": {"stress": "=100"},
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
