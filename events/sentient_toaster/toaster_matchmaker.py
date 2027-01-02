# Crumbles the Matchmaker
# Drawn while Crumbles is your pet and you're single: it plays cupid.

EVENT = {
    "id": "toaster_matchmaker",
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"flags": ["pet_toaster"], "pets": {"min": 1}, "partner": "single"},
    "title": "Crumbles the Matchmaker",
    "description": (
        "Crumbles has decided you are lonely. It has been chatting online "
        "with a very nice smart fridge three doors down, and that fridge "
        "has a single human.\n\n"
        '"I have arranged everything," Crumbles announces. "You have a '
        'date. Tonight. I have ironed your shirt. Badly."'
    ),
    "options": [
        {
            "label": "Go on the date",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": [
                            "degree",
                        ],
                    },
                    "success": "The date goes brilliantly. You both have degrees and neither uses them. You agree to see each other again.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "toaster_job_coach",
                            },
                        ],
                    },
                    "success": "Crumbles coached you beforehand, as if it were an interview. It works. You agree to see each other again.",
                    "failure": "You answer 'where do you see yourself in five years?' before they can ask anything else. It's never going to work.",
                },
            ],
            "description": "Crumbles worked so hard on this.",
            "critical_success": "It's magic. You talk for hours and laugh until your sides hurt. Meanwhile Crumbles and the fridge hold paws, or plugs. Everyone's in love.",
            "success": "The date goes brilliantly. You've got lots in common, starting with talking appliances. You agree to see each other again.",
            "mild_success": "The date is nice, if awkward. They agree to a second one, mainly to meet Crumbles.",
            "mild_failure": "The date is fine, but you spend all evening talking about your toaster. They politely say they're 'not ready for a pet'.",
            "failure": "Your date turns out to be allergic to crumbs. Also, they hate toast. It's never going to work.",
            "critical_failure": "Crumbles sneaks along and keeps popping up from behind a plant to give you 'tips'. Your date leaves before the starters.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Let Crumbles cook a romantic dinner",
            "description": "Invite them round. Candles. Toast.",
            "difficulty": "hard",
            "critical_success": "Crumbles makes a five-course dinner, all toast, all perfect. Your date is speechless. By dessert (French toast) you're holding hands.",
            "success": "Crumbles makes heart-shaped toast with every topping you can think of. Your date is charmed and stays late. It's the start of something.",
            "mild_success": "Dinner is a bit crunchy, but your date thinks it's adorable. They'd like to see you again.",
            "mild_failure": "Crumbles gets jealous halfway through and burns your date's toast on purpose. Your date loses interest.",
            "failure": "Crumbles overheats from nerves and sets off the smoke alarm. You finish the date standing in the garden in the rain. It doesn't go anywhere.",
            "critical_failure": "Crumbles launches the dessert at your date's face. It's an accident, Crumbles says. Your date doesn't believe it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Cancel and have a night in with Crumbles",
            "description": "You and your toaster, a film and some crumpets.",
            "critical_success": "You and Crumbles watch three films, eat a mountain of crumpets and laugh until midnight. Your best night at home ever. Who needs a date?",
            "success": "A cosy night in. Crumbles is a bit disappointed, but warms up when you let it pick the film.",
            "mild_success": "The night in is nice, though Crumbles keeps sighing at the romantic bits.",
            "mild_failure": "Crumbles sulks because its plan was ruined. It only makes cold toast all night.",
            "failure": "Crumbles calls the fridge to apologise and cries steam all evening. The film is ruined.",
            "critical_failure": "Crumbles invites the fridge and its human round anyway, without telling you. You answer the door in your dressing gown with butter on your chin.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Set Crumbles up instead",
            "description": "It clearly likes that fridge.",
            "critical_success": "Crumbles and the fridge become the street's most famous couple. You become friends with the fridge's human, and the whole street throws them a party.",
            "success": "Crumbles goes on a date with the fridge and comes home glowing pink. It's the happiest you've ever seen it.",
            "mild_success": "The date goes well, though the fridge is a bit cold at first. Crumbles is hopeful.",
            "mild_failure": "Crumbles gets so nervous it trips its own fuse. You have to carry it home.",
            "failure": "The fridge says it's 'just not into small appliances'. Crumbles is heartbroken and plays sad songs on repeat.",
            "critical_failure": "Crumbles proposes on the first date. The fridge freezes. Literally. You spend the evening defrosting it with a hairdryer.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
        },
    ],
}
