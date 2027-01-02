# The Mystery Valentine

EVENT = {
    "id": "season_valentines_mystery_card",
    "season": "valentines",
    "weight": 2,
    "title": "The Mystery Valentine",
    "description": (
        "It's Valentine's week, and a pink envelope has been pushed under "
        "your door. Inside is a card covered in glitter, three hearts and "
        "a poem that rhymes 'you' with 'you'.\n\n"
        "It's signed only: 'Guess who? xxx'. The glitter is already "
        "everywhere. It will be everywhere forever."
    ),
    "options": [
        {
            "label": "Investigate like a detective",
            "description": "Handwriting analysis. Glitter forensics. Suspects.",
            "critical_success": "You solve it in a day: the card is from the whole street, who work together every Valentine's to cheer someone up. You're invited to their secret party. You are now a member.",
            "success": "You trace the glitter to a craft shop and the craft shop to a shy, lovely neighbour who just wanted you to smile. You do. A new friendship begins.",
            "mild_success": "Your investigation narrows it down to eleven suspects, one of whom is a cat. You never solve it, but you meet a lot of nice people asking.",
            "mild_failure": "You accuse the wrong neighbour, loudly, in the post office. They're flattered, then confused, then not speaking to you.",
            "failure": "Your evidence wall of string and photos gets so big that your friends sit you down for a serious talk. Nobody admits to the card.",
            "critical_failure": "You follow the glitter trail for an hour and it leads back to your own front door. You may have sent it to yourself last year. Perhaps this happens every year.",
            "text_variants": [
                {
                    "conditions": {"lovers": {"min": 1}},
                    "success": "You trace the glitter to a craft shop. It was {lover}, who wanted something with your name on it for once.",
                    "mild_failure": "You accuse two innocent neighbours before the glitter trail leads to {lover}'s handbag, then stops. You decide not to ask where else they've been sending cards.",
                    "failure": "Your evidence wall of string includes {lover}. Anyone who visits now knows.",
                },
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "standing": {"mild_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Pin it proudly on the fridge",
            "description": "Somebody out there thinks you're great. That's enough.",
            "critical_success": "Every time you open the fridge, the card makes you grin. Your whole week glows, and by Friday you've complimented six strangers.",
            "success": "You don't need to know who sent it. You feel warm, admired and very slightly sparkly.",
            "mild_success": "It's a lovely boost, though you do catch yourself staring at the postman a bit too long.",
            "mild_failure": "The magnet keeps falling off and the card keeps landing in the butter. It's a romance, but a greasy one.",
            "failure": "The not-knowing starts to eat at you. Every neighbour's 'good morning' now sounds suspicious.",
            "critical_failure": "The glitter spreads. It's in the milk, the bed, your eyebrows. You will sparkle at your own funeral.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Show it to {partner}",
            "description": "Honesty is romantic. Probably.",
            "conditions": {"partner": ["dating", "married"]},
            "critical_success": "{partner} laughs so hard they have to sit down, then confesses: they sent it, in disguise, as a test of your detective skills. You fail the test, but it's the best Valentine's ever.",
            "success": "{partner} is delighted rather than jealous, and the two of you spend the evening inventing ridiculous suspects. Very bonding.",
            "mild_success": "{partner} shrugs and says it's sweet, then checks the handwriting against everyone you know. Twice.",
            "mild_failure": "{partner} goes very quiet and starts reading the poem aloud in a dramatic voice. It's not affectionate.",
            "failure": "{partner} decides it's from your ex and does some very serious sulking. Dinner is eaten in silence.",
            "critical_failure": "{partner} hires an actual private investigator. The investigator sends you both a bill and, worse, a Valentine.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": -100},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
        },
        {
            "label": "Send one back. To everyone.",
            "description": "Fight glitter with glitter.",
            "critical_success": "You post a glittery card to every house on the street. Love spreads like the glitter itself, and you become the street's official Valentine. Someone bakes you a cake.",
            "success": "Your pile of Valentines is a huge success. The street is full of smiling, faintly sparkling people, and they know your name now.",
            "mild_success": "Most people love it. Two are baffled, and one returns it marked 'not known at this address', which is their address.",
            "mild_failure": "You run out of envelopes halfway, so half the street feels loved and the other half feels left out on purpose.",
            "failure": "Your cards arrive soaked by the rain, glued shut with glitter. It looks like the street has been sent ransom notes.",
            "critical_failure": "A neighbour reads yours as a proposal and says yes in front of everyone. Untangling it takes a week and a written statement.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
