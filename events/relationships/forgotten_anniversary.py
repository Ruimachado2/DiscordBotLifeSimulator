# The Forgotten Anniversary

EVENT = {
    "id": "rel_forgotten_anniversary",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Forgotten Anniversary",
    "description": (
        "{partner} comes downstairs in their best outfit, holding a small "
        "wrapped box, and says 'Happy anniversary!'\n\n"
        "It is your anniversary. You did not know that. You have nothing. "
        "You have a banana and four minutes."
    ),
    "options": [
        {
            "label": "Present the banana with confidence",
            "description": "It's a symbol. Of something.",
            "critical_success": "You give a speech about the banana so moving that {partner} cries. It's now your anniversary tradition. You get a banana-shaped cake every year.",
            "success": "{partner} laughs so hard they forgive you instantly. The banana goes in a frame. Nobody asks.",
            "mild_success": "{partner} is amused but not fooled. You promise a proper dinner. They keep the banana as evidence.",
            "mild_failure": "{partner} accepts the banana coldly and eats it in front of you, slowly, while making eye contact.",
            "failure": "{partner} takes the banana and throws it out of the window. It hits the postman. He wants an apology too.",
            "critical_failure": "{partner} opens their present for you: a plaque that says 'Remember'. They take it back and give it to next door's cat.",
            "text_variants": [
                {
                    "conditions": {
                        "partner": "married",
                        "happened": [{"event": "rel_wedding_day"}],
                    },
                    "success": "{partner} laughs so hard they forgive you instantly. 'At least it isn't a goat,' they say, and have the banana framed next to the wedding photos.",
                    "critical_success": "{partner} takes the banana, gets a little teary, and says it's the best thing anyone's brought to a celebration since the goat.",
                    "mild_failure": "'The goat brought more than this,' says {partner}, and eats the banana without breaking eye contact.",
                    "failure": "{partner} throws the banana out of the window and says the goat at your wedding made more effort.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
        },
        {
            "label": "Pretend you've planned a surprise",
            "conduct": "shifty",
            "description": "'Get your shoes on. Don't ask questions.'",
            "critical_success": "You hop on the first bus and end up at a gorgeous seaside hotel with one room left. {partner} thinks you planned it for months.",
            "success": "You wander aimlessly and stumble on a lovely pub with a view. {partner} is completely fooled and very happy.",
            "mild_success": "You end up at a bus station café. {partner} plays along. The scone is surprisingly good.",
            "mild_failure": "You walk around for three hours. The surprise turns out to be the tip. {partner} sees through everything.",
            "failure": "You end up at a friend's. They also forgot. They make beans on toast.",
            "critical_failure": "You end up at {partner}'s ex's house, by accident, on your anniversary. They answer the door in a dressing gown.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+L", "money": "-S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Confess and grovel",
            "conduct": "honest",
            "description": "On your knees. Full honesty.",
            "critical_success": "{partner} confesses they forgot last year and bought the present this morning. You both laugh until you cry.",
            "success": "{partner} appreciates the honesty. You spend the day together doing whatever they like. It's lovely.",
            "mild_success": "{partner} forgives you, eventually, but books the most expensive restaurant in town. On you.",
            "mild_failure": "{partner} forgives you in words. In actions, they hide the remote for a week.",
            "failure": "{partner} lists every other date you've forgotten. It takes forty minutes. There's a laminated chart.",
            "critical_failure": "{partner} has recorded your confession and plays it at every family gathering from now on.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rel_shared_calendar",
                                "option": "make_a_colour_coded_system",
                                "outcome": "win",
                                "within_days": 30,
                            }
                        ]
                    },
                    "success": "{partner} points out that it's on the colour-coded calendar, in gold, then forgives you because you honestly look so surprised.",
                    "failure": "{partner} opens the colour-coded calendar and reads out the reminder you dismissed. Three times. It's in gold.",
                    "mild_failure": "{partner} forgives you, then adds a new colour to the calendar called 'You Forgot'.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-M"},
            "money_lost": {"mild_success": "-M"},
        },
        {
            "label": "Buy everything in the corner shop",
            "description": "Flowers, chocolates, a lottery ticket and some firelighters.",
            "critical_success": "The lottery ticket wins! {partner} decides you are the most romantic person who has ever lived.",
            "success": "You come back with a huge armful of corner-shop treasure. {partner} is touched by the effort, and the crisps.",
            "mild_success": "The flowers are from the petrol station, but they're the thought that counts.",
            "mild_failure": "The chocolates are out of date and the flowers are plastic. {partner} gives you one look.",
            "failure": "The card you grabbed says 'Sorry for your loss'. {partner} reads it twice.",
            "critical_failure": "The firelighters go off in the bag on the way home. You arrive with flowers that are on fire.",
            "checks": {"money": 1},
            "effects": {"money": "-M", "happiness": "+M"},
            "critical_success_effects": {"money": "+XL"},
        },
    ],
}
