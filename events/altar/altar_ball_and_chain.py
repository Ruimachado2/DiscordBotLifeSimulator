# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_altar_ball_and_chain [altar/after_altar_ball_and_chain.py]: learn_to_love_it on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Getting rid of Grizelda's ball and chain (altar_offering.py, the second smash).

EVENT = {
    "id": "altar_ball_and_chain",
    "title": "The Ball and Chain",
    "description": (
        "The iron ball Grizelda chained to your ankle clanks along behind you "
        "everywhere: to the park, to the shops, to the toilet at 3am. It has the letter G "
        "on it. It has started to feel like it has opinions.\n\n"
        "Today you've had enough."
    ),
    "faction": None,
    "conditions": {"flags": ["ball_and_chain"]},
    "weight": 2,
    "options": [
        {
            "label": "Pay a blacksmith to cut it off",
            "description": "There's one at the craft fair. He has a beard and a big saw.",
            "critical_success": "One swing and it's off. The blacksmith keeps the ball as a doorstop and gives you a discount for the story.",
            "success": "After an hour of sparks and swearing, you're free. Your ankle is so light you keep tripping over nothing.",
            "mild_success": "It's off. So is a bit of your sock. A fair price.",
            "mild_failure": "The saw breaks. The blacksmith refunds half and stares at the G for a long time.",
            "failure": "He can't cut it. 'That's goddess iron, that is,' he says, and charges you anyway.",
            "critical_failure": "The chain cuts the saw. The blacksmith charges you for the saw.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "fitness": "+S", "stress": "-M"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["-ball_and_chain"]},
            "money_gained": {"mild_failure": "+M"},
        },
        {
            "label": "Pick the lock with a hairpin",
            "description": "You've seen it in films.",
            "critical_success": "Click. Free. You feel like a master criminal. Grizelda, somewhere, sighs.",
            "success": "Ninety minutes of fiddling, and the lock gives. You're free!",
            "mild_success": "You get it open, then accidentally lock it to the radiator, then open it again. Free.",
            "mild_failure": "The hairpin snaps off in the lock. Now it can't be opened at all.",
            "failure": "You spend all night on it and give yourself a cramp in both hands.",
            "critical_failure": "The lock grows a second lock, just to annoy you.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-ball_and_chain"]},
        },
        {
            "label": "Beg Grizelda's forgiveness",
            "description": "Go back to the altar. On your knees. Dragging the ball.",
            "critical_success": "She lets you beg for exactly the right amount of time, then the chain falls off. 'Don't do it again.' You won't.",
            "success": "After a long and embarrassing apology, the chain opens with a click. She's still cross, but less.",
            "mild_success": "She lets you off, but makes you promise to dust her statue every Sunday.",
            "mild_failure": "She listens, sighs, and does nothing. The ball clanks smugly.",
            "failure": "She says 'not yet'. You drag the ball home in the rain.",
            "critical_failure": "She adds a second, smaller ball. 'For company,' she says.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "sets": {"flags": ["-ball_and_chain"], "rep": {"goddess": "+2"}},
        },
        {
            "text_variants": [
                {
                    "conditions": {"cast": {"hamster": "met"}},
                    "success": "Gerald is taken, so you name the ball Other Gerald. Gerald the hamster inspects it and allows it. Your legs are getting really strong.",
                    "failure": "Other Gerald rolls down a hill and takes you with him. Gerald the hamster watches, unsurprised.",
                }
            ],
            "label": "Learn to love it",
            "description": "It's a way of life now. Great exercise for your legs.",
            "critical_success": "You start lifting it every morning. You've never been fitter. People ask where you got it.",
            "success": "You name the ball Gerald and take him for walks. Your legs are getting really strong.",
            "mild_success": "You've stopped noticing it, mostly. Your left leg is enormous.",
            "mild_failure": "You trip over Gerald on the stairs.",
            "failure": "Gerald rolls down a hill and takes you with him.",
            "critical_failure": "Gerald rolls into the canal and takes you with him.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Take it to the Gym Chads",
            "description": "Somebody there can lift much heavier things.",
            "critical_success": "Big Winston snaps the chain while weeping with admiration for how long you've carried it. Your legs are magnificent.",
            "success": "Bernadette breaks it with her elbows. There is hugging.",
            "mild_success": "Tiny Desmond stretches the chain until it gives up, link by link. It takes all afternoon and four protein shakes.",
            "mild_failure": "They can't break it, but everyone does sets with it.",
            "failure": "Winston drops it on his toe and is so brave about it that you all cry.",
            "critical_failure": "The ball rolls through the wall of the gym. The Chads are very understanding and very sad.",
            "conditions": {
                "flags": ["item_gym"],
            },
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "stress": "-M",
            },
            "sets": {
                "flags": ["-ball_and_chain"],
                "rep": {
                    "gym_chads": "+1",
                },
            },
        },
    ],
}
