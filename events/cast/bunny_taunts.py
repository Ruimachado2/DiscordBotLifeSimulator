# The bunny-suit man taunts a depressed character. While he's in their
# life, good days lift less gloom and the depression's own events are
# harder (engine/depression.py).

EVENT = {
    "id": "cast_bunny_taunts",
    "title": "He's Back",
    "description": (
        "You wake at 3am and {bunny} is sitting at the end of the bed, in the dark, in "
        "the bunny suit. He's reading a notebook titled YOUR FAILURES, VOLUME 4.\n\n"
        "'Page one,' he says brightly. 'You haven't opened the curtains in a week.' "
        "Nothing else in the house stirs, not even the smoke alarm."
    ),
    "conditions": {"cast": {"bunny": "met"}, "flags": ["depressed"]},
    "stages": ["young_adult", "adult", "senior"],
    "weight": 4,
    "options": [
        {
            "label": "Argue back",
            "description": "Read him a list of your own. Your wins.",
            "critical_success": "Your list is longer than you expected. {bunny} listens, then quietly closes his notebook. 'Fair,' he says, and the room feels warmer.",
            "success": "You remember three good things you did this month and say them out loud. {bunny} has no answer. He sulks off into the wardrobe.",
            "mild_success": "You only think of one win, but it's a good one. {bunny} rolls his painted eyes and skips to page two anyway.",
            "mild_failure": "You start your list and go blank. {bunny} writes that down too.",
            "failure": "{bunny} has an answer for every one of your wins. He's been taking notes for years. Somehow.",
            "critical_failure": "{bunny} turns to page one hundred. It's about you. All the pages are about you. The sun comes up while he's still reading.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"gloom": "-2", "cast": {"bunny": "-1"}},
            "failure_sets": {"gloom": "+1"},
        },
        {
            "label": "Pull the duvet over your head",
            "description": "He's not real. He's not real. He's not real.",
            "critical_success": "You fall asleep under the duvet. In the morning there's nobody there, and for once you believe there never was.",
            "success": "When you peek out, the end of the bed is empty. There's a dent in the duvet, but that could be anything.",
            "mild_success": "He keeps reading, but muffled by the duvet it sounds like a radio in another house. You drift off eventually.",
            "mild_failure": "You can still hear him, every word, through the duvet. He's moved on to your haircut.",
            "failure": "{bunny} gets under the duvet too. 'Cosy,' he says. You don't sleep at all.",
            "critical_failure": "When you finally peek out it's midday, and {bunny} has written YOUR FAILURES, VOLUME 5 on your bedroom wall. In crayon. In your handwriting.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "sets": {"cast": {"bunny": "+0"}},
            "failure_sets": {"gloom": "+1"},
        },
        {
            "label": "Offer him a cup of tea",
            "description": "If he's staying, he can at least be civil.",
            "critical_success": "{bunny} accepts, drinks it through the mouth hole and says, softly, 'nobody ever asks.' He puts the notebook away. You talk till dawn.",
            "success": "Over tea, {bunny} is almost pleasant. He only mentions one of your failures, and he says sorry after.",
            "mild_success": "{bunny} takes the tea, says it's too milky and drinks it anyway. The notebook stays shut, for now.",
            "mild_failure": "{bunny} takes the tea and reads the notebook out over it. Page six is about how you make tea.",
            "failure": "{bunny} pours the tea into the pot plant. 'That's for page seven,' he says.",
            "critical_failure": "When you come back with the tea, he's gone, and the notebook is open on the pillow. It's your diary. You don't keep a diary.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"gloom": "-1", "cast": {"bunny": "+2"}},
            "failure_sets": {"cast": {"bunny": "-1"}, "gloom": "+1"},
        },
        {
            "label": "Call a helpline",
            "description": "Talk to someone who's definitely real.",
            "critical_success": "The person on the phone is kind and patient, and doesn't laugh about the bunny. By the end of the call, the end of the bed is empty.",
            "success": "Talking helps. {bunny} sits quietly through the whole call, then leaves without a word. Rude, but welcome.",
            "mild_success": "The call helps a bit. {bunny} keeps whispering 'tell them about the bunny', so you don't.",
            "mild_failure": "You're on hold for a long time. {bunny} hums along to the hold music. He knows all the words. It has no words.",
            "failure": "You get through, but can't find the words. {bunny} finds plenty of words, and says them all in your ear.",
            "critical_failure": "The line goes dead, and the next voice on it is {bunny}'s. 'Hello, you're through to me,' he says. 'You're always through to me.'",
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} wakes, puts the kettle on and holds your hand while you ring. {bunny} can't get a word in, and leaves.",
                    "failure": "You ring, but can't find the words, and don't want to wake {partner}. {bunny} finds plenty of words for you.",
                }
            ],
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"gloom": "-3"},
            "failure_sets": {"gloom": "+1"},
        },
    ],
}
