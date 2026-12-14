# The Eye Test
# Something odd is happening to your eyes. Possibly several somethings.

EVENT = {
    "id": "spider_optician",
    "conditions": {"flags": ["spider_powers"]},
    "title": "The Eye Test",
    "description": (
        "You've been seeing things from the back of your head lately. Not "
        "metaphorically. You can actually read the clock behind you.\n\n"
        "The optician on the high street has a sign: 'ALL EYES WELCOME'. "
        "You hope they mean it."
    ),
    "options": [
        {
            "label": "Get a proper eye test",
            "description": "Read the letters. All eight sets of them.",
            "critical_success": "The optician is thrilled and gives you a free pair of very wide glasses. You can see the whole town at once, and it's lovely.",
            "success": "Perfect eyesight, all round. The optician gives you a sticker and a slightly worried smile.",
            "mild_success": "Your eyes are fine, but your notes now say 'all directions'. You have to come back every month.",
            "mild_failure": "You read the chart out loud. Then the chart behind you. Then the optician's shopping list. He asks you to leave.",
            "failure": "The optician faints. You have to explain the whole thing to a nurse, a manager and a journalist.",
            "critical_failure": "You blink all your eyes at once. The optician screams, the frames fall off the wall and you go home with nothing but a bill.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Buy a really big hat",
            "description": "What nobody can see can't hurt you.",
            "critical_success": "The hat is magnificent. People think you're a fashion icon, and nobody ever spots the extra eyes.",
            "success": "A lovely wide-brimmed hat. Nobody suspects a thing.",
            "mild_success": "The hat hides it, but it's very big. You keep getting stuck in doorways.",
            "mild_failure": "The wind takes the hat on the high street. Twelve shoppers see the back of your head blink.",
            "failure": "The hat is so ugly people stare at you more than ever.",
            "critical_failure": "A pigeon nests in the hat while you're wearing it. It peers out of the brim with you, like a tiny feathered lookout.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Use it to win at everything",
            "description": "Nobody can sneak up on you now. Cards, darts, hide-and-seek...",
            "critical_success": "You win the pub darts league, the quiz and the raffle in one night. They put your photo on the wall, eyes and all.",
            "success": "You clean up at the pub. Nobody can work out how you saw that dart coming from behind.",
            "mild_success": "You win a few games, then get called a cheat. You keep the winnings, though.",
            "mild_failure": "Seeing in all directions at once makes you dizzy. You throw a dart at the landlord.",
            "failure": "You're banned from three pubs for 'unnatural awareness'.",
            "critical_failure": "You win so much that a gang of card sharks chases you into the canal. You can see them laughing in every direction.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-M", "health": "-S"},
        },
        {
            "label": "Ignore it and hope it goes away",
            "description": "It's probably just tiredness.",
            "critical_success": "The extra eyes settle down and close politely. You only open them at parties.",
            "success": "You get used to it. Seeing the back of your own head is quite relaxing, really.",
            "mild_success": "It doesn't go away, but you stop noticing. Mostly.",
            "mild_failure": "You keep seeing what's behind you in the bath. You stop having baths.",
            "failure": "You can't sleep: there's always one eye open. You lie awake watching the ceiling, the wall and the wardrobe.",
            "critical_failure": "One of the extra eyes gets an eyelash in it. For a week. You can't reach it. Nobody can reach it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    ],
}
