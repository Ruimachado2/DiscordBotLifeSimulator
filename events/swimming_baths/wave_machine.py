# Waves in Five Minutes

EVENT = {
    "id": "swim_wave_machine",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Waves in Five Minutes",
    "description": "A loud horn sounds. The wave machine is about to come on, and today someone has turned the dial past the little drawing of a duck.",
    "options": [
        {
            "label": "Stand at the deep end",
            "description": "Meet it like a sailor.",
            "critical_success": "You ride the biggest wave the centre has ever made and are set down gently on a sunlounger.",
            "success": "You bob magnificently. This is what you were built for.",
            "mild_success": "You ride most of them. The last one takes your dignity and one armband, not yours.",
            "mild_failure": "You're slapped in the face at regular intervals for ten minutes.",
            "failure": "You're washed the length of the pool and deposited among the flip-flops.",
            "critical_failure": "The wave takes you over the edge, through the double doors and into a yoga class.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -15,
            },
            "critical_failure_sets": {
                "flags": ["mood_soggy"],
            },
        },
        {
            "label": "Paddle in the shallows",
            "description": "Ankles only.",
            "critical_success": "The waves bring you a lost wedding ring. The owner sobs and insists you take a reward.",
            "success": "Lovely. Like the seaside, but warm and with vending machines.",
            "mild_success": "Nice enough, though a floating plaster keeps following you.",
            "mild_failure": "A wave comes much further up than advertised and takes your towel.",
            "failure": "You're knocked over in eight inches of water, in front of people.",
            "critical_failure": "You sit down as the big one arrives and get filled with water in places you didn't expect.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Ask who turned the dial",
            "description": "Someone did this.",
            "critical_success": "You find the culprit, a pensioner with a grin, and she teaches you her secret surfing stance.",
            "success": "You point it out in time and the staff thank you with a free swim voucher and a warm handshake.",
            "mild_success": "They turn it down a bit. The little duck drawing is respected again.",
            "mild_failure": "Nobody will admit to anything and the waves carry on.",
            "failure": "You lean over to look at the dial and accidentally turn it further.",
            "critical_failure": "You're blamed. Your photo goes by the dial with the words Not This One.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+XS",
            },
        },
        {
            "label": "Ride it out on the octopus",
            "description": "You two have history.",
            "critical_success": "You and the octopus take the big one together and sail the length of the pool to applause.",
            "success": "The octopus remembers you. You rise and fall like royalty and never get your hair wet.",
            "mild_success": "A fine ride until the octopus turns round and you're underneath.",
            "mild_failure": "It is a different octopus and it wants nothing to do with you.",
            "failure": "The octopus throws you at the first wave.",
            "critical_failure": "You and the octopus go through the double doors into the yoga class.",
            "conditions": {
                "happened": [
                    {
                        "event": "swim_inflatable_session",
                        "option": "lie_on_the_octopus",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Swim it the way the Pond does",
            "key": "member_ride_the_pond_way",
            "description": "You picked it up at receptions.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "You go over every wave with your knees out. The lifeguard asks for lessons.",
            "success": "Kick, glide, blink. You bob through the lot as if it were a puddle.",
            "mild_success": "You stay afloat, in an undignified shape.",
            "mild_failure": "Frogs, you remember too late, simply go to the bottom and wait.",
            "failure": "Your legs don't bend that way. The wave doesn't care.",
            "critical_failure": "You're washed into the shallow end in the full splits, croaking.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
