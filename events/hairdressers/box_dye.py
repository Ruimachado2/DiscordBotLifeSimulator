# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hair_dye_roots [hairdressers/dye_roots.py]: guess_the_timing on a loss (in 4 to 8 days)
# --- End of story links ---

# A Shade Called Autumn Whisper

EVENT = {
    "id": "hair_box_dye",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Shade Called Autumn Whisper",
    "description": "The box shows a smiling woman with rich chestnut hair. The instructions are folded into a very small square and printed in seven languages.",
    "options": [
        {
            "label": "Follow every step",
            "description": "Gloves, timer, patch test.",
            "critical_success": "Your hair comes out shining like a chestnut. Someone stops you in the street to ask your secret.",
            "success": "A warm, even chestnut. The smiling woman on the box would be proud.",
            "mild_success": "Lovely colour, apart from one patch at the back you'll never see.",
            "mild_failure": "It comes out more 'damp cardboard' than chestnut.",
            "failure": "The timer was the oven timer and it never went. Your hair is a deep purple.",
            "critical_failure": "You're a bright traffic-cone orange, and so are the towels and the bath.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "money_lost": {"critical_failure": -90},
        },
        {
            "label": "Guess the timing",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_dye_roots",
                                "option": "say_you_meant_it",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You rinse at exactly the right moment. Nobody needs to know you didn't mean this one either.",
                    "failure": "It's green. You're going to have to say you meant it again.",
                },
            ],
            "description": "Leave it on until it looks about right.",
            "critical_success": "Instinct wins. It's the best colour anybody in your postcode has ever had.",
            "success": "You rinse at exactly the right moment, by sheer luck.",
            "mild_success": "A nice shade, though your ears have taken some of it too.",
            "mild_failure": "Your scalp and forehead are now a matching set.",
            "failure": "It's green. Not alarmingly green, but no one would call it autumn.",
            "critical_failure": "It's so black that light goes in and doesn't come out. Cats are uneasy.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-L"},
            "difficulty": "hard",
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Put it back in the cupboard",
            "description": "Your own colour is fine.",
            "critical_success": "Your natural colour catches the sun and someone really means it when they say it's nice. You're happy all day.",
            "success": "You feel sensible and unstained.",
            "mild_success": "You feel sensible, if slightly beige.",
            "mild_failure": "You spend the evening looking at the box and wondering.",
            "failure": "You dream about chestnut hair and wake up cross.",
            "critical_failure": "The box falls out of the cupboard, bursts, and dyes your best slippers.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_box_dye",
                                "option": "guess_the_timing",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "You remember last time, shut the cupboard firmly and feel very wise.",
                    "failure": "You've had one bad go and still can't stop thinking about having another.",
                },
            ],
        },
        {
            "label": "Ring the barber first",
            "description": "You've needed rescuing before.",
            "critical_success": "The barber talks you through it for nothing and you emerge glowing.",
            "success": "Clear orders down the telephone. A warm, even chestnut.",
            "mild_success": "He says 'ten more minutes', then has to go. It's close enough.",
            "mild_failure": "He mixes up your colour with another customer's.",
            "failure": "He puts you on hold, and the hold music is long. So is the dye.",
            "critical_failure": "You drop the telephone in the bowl.",
            "conditions": {
                "happened": [
                    {
                        "event": "hair_dye_roots",
                        "option": "throw_yourself_on_the_barber",
                        "outcome": "win",
                    },
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
