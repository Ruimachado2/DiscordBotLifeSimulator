# The Evening Zoomies

EVENT = {
    "id": "pet_evening_zoomies",
    "conditions": {"pets": {"min": 1}},
    "title": "The Evening Zoomies",
    "description": (
        "At precisely nine o'clock, {pet} has been seized by a mysterious force. It is sprinting up and down the hall, "
        "bouncing off the sofa and making a noise you have never heard.\n\n"
        "You are halfway through your tea."
    ),
    "options": [
        {
            "label": "Join in",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym"]},
                    "success": "All that time at the gym pays off. You keep pace with {pet} for three full laps and feel wonderful.",
                    "failure": "The Gym Chads taught you to lift, not to corner. You slide into the wall.",
                }
            ],
            "description": "Run with them.",
            "critical_success": "You and {pet} race round the house like champions. You feel ten years younger and your neighbours applaud through the wall.",
            "success": "You run laps with {pet}. You are out of breath but laughing, and it feels good.",
            "mild_success": "You manage three laps before needing a sit-down. {pet} carries on without you.",
            "mild_failure": "You pull a muscle on the second lap. {pet} keeps going.",
            "failure": "You slip on the rug and slide into the wall. {pet} jumps on you in celebration.",
            "critical_failure": "You trip over {pet} and land on the cold hall floor. Your tea is on the ceiling.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Protect the valuables",
            "description": "Clear the decks.",
            "critical_success": "You clear the house in ninety seconds. {pet} zooms through with nothing broken, and you feel like a stunt coordinator.",
            "success": "You hide the breakables and watch the show. Nothing is harmed.",
            "mild_success": "You save most things. The plant is a lost cause.",
            "mild_failure": "You save the vase and lose a lamp, which shatters spectacularly.",
            "failure": "You lose the vase and the lamp while holding the plant.",
            "critical_failure": "You grab the wrong thing and drop your own tea over the sofa, the carpet and your phone.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "stress": "+S"},
        },
        {
            "label": "Film it",
            "description": "This is content.",
            "critical_success": "Your video goes round the internet. {pet} is briefly famous, and you get messages from strangers all week.",
            "success": "The video is excellent and gets a lot of likes from your friends and one from your dentist.",
            "mild_success": "The video is mostly of the carpet but there is a good three seconds.",
            "mild_failure": "You film the whole thing sideways. {pet} looks like a streak of lightning.",
            "failure": "You forgot to press record. {pet} does it again, but it is not the same.",
            "critical_failure": "You step back to get a shot and walk into the door. The video is entirely of your own groan.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Ignore it and drink your tea",
            "description": "Stay calm.",
            "critical_success": "You sit through the chaos with perfect calm. {pet} winds down, joins you and falls asleep on your feet.",
            "success": "You finish your tea. The zoomies pass in five minutes and nothing is damaged.",
            "mild_success": "You finish most of your tea, bar the last sip, which is now on the wall.",
            "mild_failure": "{pet} bumps your arm and you wear half your tea.",
            "failure": "{pet} crashes into your chair and you lose all of it. The tea does not survive.",
            "critical_failure": "{pet} launches off the sofa onto your lap, and the tea goes everywhere, including the cat's dinner.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
