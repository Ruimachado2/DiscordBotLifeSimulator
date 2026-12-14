# A Knock at the Door

EVENT = {
    "id": "knock_at_the_door",
    "conditions": {"flags": ["depressed"]},
    "weight": 2,
    "title": "A Knock at the Door",
    "description": (
        "You've been ignoring messages for weeks. Now someone is "
        "knocking, and through the window you can see an old friend "
        "holding a bag of doughnuts and looking worried.\n\n"
        "They knock again."
    ),
    "options": [
        {
            "label": "Let them in",
            "description": "The flat's a mess. Let them in anyway.",
            "critical_success": "They don't mention the mess. They put the kettle on, make you laugh until you snort tea, and book in a weekly visit before they leave.",
            "success": "Doughnuts, tea and a long chat. You'd forgotten how good company feels.",
            "mild_success": "It's a bit awkward at first, but by the second doughnut you're both laughing about school.",
            "mild_failure": "You let them in but can barely talk. They stay a while, then leave a little lost for what to say.",
            "failure": "You're too worn out to be good company, and they leave early. You feel worse for it.",
            "critical_failure": "They step in, slip on a pizza box and sit down in last night's curry. The doughnuts don't survive. Neither does the conversation.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Pretend you're not home",
            "description": "Stay very still until they go.",
            "critical_success": "They leave the doughnuts on the step with a note: 'No pressure. Here when you're ready.' You read it ten times.",
            "success": "They leave eventually. You feel relieved, and a little guilty.",
            "mild_success": "They go. The doughnuts go with them, which feels like the real loss.",
            "mild_failure": "They wait twenty minutes. You hide behind the sofa for all of them.",
            "failure": "They text: 'I can see your shadow.' You don't reply. They stop texting.",
            "critical_failure": "You hide so well you fall asleep behind the sofa. They called your mum, who is now also knocking.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS", "social": "-S"},
        },
        {
            "label": "Go for a walk together",
            "description": "Fresh air, and nobody has to look at the flat.",
            "critical_success": "The walk becomes a long ramble through the park, with ducks, sunshine and the best talk you've had in months.",
            "success": "Side by side it's easier to talk. You come home tired in a good way.",
            "mild_success": "A short walk round the block. You don't say much, but it helps.",
            "mild_failure": "Halfway round you run out of steam and head home. They walk you back without a word of complaint.",
            "failure": "Everything outside feels too loud and too bright. You cut it short.",
            "critical_failure": "A goose chases you both across the park. Your friend loses a shoe. You lose what was left of your will to go outside.",
            "checks": {"health": 1},
            "effects": {"fitness": "+S", "happiness": "+S", "stress": "-S"},
            "sets": {"gloom": "-2"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Tell them the truth",
            "description": "That you're not OK, and haven't been for a while.",
            "critical_success": "They listen to every word, hug you for a long time, and help you make a doctor's appointment there and then. You feel a weight shift.",
            "success": "Saying it out loud is terrifying, and then it isn't. They get it. You're not on your own with this any more.",
            "mild_success": "You manage to say some of it. They don't have the answers, but they're on your side.",
            "mild_failure": "You start to explain, then lose your nerve and say you're 'just tired'. They don't believe you, but they let it go.",
            "failure": "The words won't come out right and you both end up talking about the weather.",
            "critical_failure": "You pour your heart out. They nod along, then admit they only came round to ask for their lawnmower back.",
            "difficulty": "hard",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S", "stress": "-M"},
            "sets": {"gloom": "-4"},
            "failure_effects": {"happiness": "-XS"},
        },
    ],
}
