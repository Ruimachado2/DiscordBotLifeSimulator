# The Clocks Went Forward
# Nobody told you. The sun is rising an hour early.

EVENT = {
    "id": "vamp_clocks_forward",
    "forms": ["vampire"],
    "weight_grows": 0.3,
    "no_tokens": True,
    "title": "The Clocks Went Forward",
    "description": (
        "You're strolling home from a lovely evening out, humming. You "
        "have a whole hour before dawn.\n\n"
        "Then a bird starts singing. Then another. Your phone buzzes: "
        "'Reminder: the clocks went forward last night.' The sky is "
        "going pink. You are twenty minutes from home."
    ),
    "options": [
        {
            "label": "Run for it",
            "description": "Every second counts.",
            "critical_success": "You sprint home faster than you've ever moved and dive into your coffin as the first ray hits the doormat. Personal best.",
            "success": "You make it home with seconds to spare, a little steamy round the edges.",
            "mild_success": "You get home, but your ears are slightly toasted. They're crispy for a week.",
            "mild_failure": "You make it, but you're smoking like a kipper. The neighbours call the fire brigade.",
            "failure": "The sun catches you on the doorstep. You fall into your coffin a little on fire.",
            "critical_failure": "You take a shortcut through the park, which is very open and very sunny. You arrive home as mostly smoke.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M", "health": "-S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Forgot the clocks went forward. The sunrise was very punctual",
        },
        {
            "label": "Hide in a wheelie bin",
            "description": "Dark, close and slightly smelly.",
            "critical_success": "The bin is the cosiest, darkest place you've ever slept. Nobody bothers you all day. You wake up refreshed.",
            "success": "A long, smelly day in a wheelie bin. You survive. That's what matters.",
            "mild_success": "You survive, but a fox joins you around lunchtime. You share the space.",
            "mild_failure": "It's bin day. You're wheeled to the kerb and nearly into the lorry.",
            "failure": "The bin lorry takes you. You spend the day at the tip under a mattress.",
            "critical_failure": "Someone opens the lid to put in a pizza box at noon. You get a faceful of daylight and a slice of pepperoni.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M", "happiness": "-M"},
        },
        {
            "label": "Knock on a stranger's door",
            "description": "Please, I just need somewhere dark for the day.",
            "critical_success": "A sweet old lady lets you in, puts you in her airing cupboard and brings you a hot water bottle. You visit every week now.",
            "success": "A young couple lets you sleep in their loft. They think you're just a goth with a hangover.",
            "mild_success": "They let you in, but you have to sleep under the stairs with the hoover.",
            "mild_failure": "They let you in, then open all the curtains to 'brighten the place up'. You spend the day under the sofa.",
            "failure": "They slam the door in your face. You have to try three more houses with your coat over your head.",
            "critical_failure": "You knock on the Vampire Hunters' Guild's front door. They're delighted to see you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Knocked on the wrong door at dawn. It was the vampire hunters' clubhouse",
        },
        {
            "label": "Bury yourself in a flowerbed",
            "description": "Old-fashioned, but it works.",
            "critical_success": "You dig in, sleep beautifully among the tulips and wake up smelling of roses. The park keeper never knew.",
            "success": "A day underground. Peaceful, if a bit wormy.",
            "mild_success": "You survive, but a dog digs up one of your feet and runs off with your shoe.",
            "mild_failure": "The council plants new bulbs on top of you at noon. You get daffodils in your ears.",
            "failure": "A park keeper waters the flowerbed. Repeatedly. You wake up as mud.",
            "critical_failure": "A school class plants a tree on you for a charity event. You're stuck there until autumn.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-M", "happiness": "-S"},
        },
    ],
}
