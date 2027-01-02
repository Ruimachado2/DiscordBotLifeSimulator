# Friendly visit: the vampires like the character.

EVENT = {
    "id": "faction_vampire_invitation",
    "title": "An Invitation, Sealed in Red Wax",
    "description": "A raven drops a heavy envelope on your doorstep. Inside, in beautiful handwriting: 'The Count requests the pleasure of your company at the Midnight Ball. Dress: black. Bring: nothing. Especially not garlic.'\n\nYour new vampire friends have vouched for you.",
    "faction": "vampires",
    "conditions": {"rep": {"vampires": {"min": 4}}},
    "weight": 2,
    "options": [
        {
            "label": "Go to the ball",
            "description": "One dance with the undead.",
            "critical_success": "You dance until three, charm a duchess from 1610 and leave with a velvet cape as a present. You've never felt so glamorous.",
            "success": "A gorgeous night of candlelight and waltzes. Nobody bites you. Everyone compliments your neck, though.",
            "mild_success": "It's lovely, if a little cold. The punch is red and you don't ask.",
            "mild_failure": "You step on a countess's cape. She smiles very widely. Too widely.",
            "failure": "You're the only one who shows up in a reflection. People keep looking at the mirror, then at you.",
            "critical_failure": "You bring garlic bread out of habit. The ball is evacuated, and you're escorted home by a bat.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "faction_vampire_night_bus",
                                "option": "help_him_find_his_stop",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The lost gentleman from the night bus is here and introduces you to everyone as 'my guide'. You waltz until dawn.",
                    "failure": "Your friend from the night bus tries to vouch for you, then asks loudly about buses all evening. People stare.",
                },
                {
                    "conditions": {"form": ["vampire", "ghost"]},
                    "success": "A gorgeous night of candlelight and waltzes. For once, nobody asks why you're so pale.",
                    "failure": "You spend an hour queuing for the mirror to check your hair. There's nobody in it. There never is. People were too polite to say.",
                },
            ],
        },
        {
            "label": "Ask the Count for a favour",
            "description": "It helps to know powerful people.",
            "critical_success": "The Count makes one phone call. Your money worries vanish, along with the bank manager who caused them.",
            "success": "The Count lends you a small bag of very old gold coins. 'Pay me back in a hundred years,' he says.",
            "mild_success": "The Count writes you a letter of recommendation. It's in Latin, but it seems to impress people.",
            "mild_failure": "The Count agrees, but asks for 'a small favour in return, one day'. You don't like how he says it.",
            "failure": "The Count is offended you asked. Vampires don't do favours on the first ball.",
            "critical_failure": "The Count grants your favour, then sends a bill. It's in blood. It's a lot of blood.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"health": -20},
            "difficulty": "hard",
            "sets": {"rep": {"vampires": "-1"}},
        },
        {
            "label": "Send your regrets",
            "description": "You need your sleep. They don't.",
            "critical_success": "You send a lovely card. The Count writes back to say he understands, and sends a fruit basket full of blood oranges.",
            "success": "You stay home and sleep well. The vampires don't mind: they have all eternity.",
            "mild_success": "You decline politely. A bat sits outside your window looking disappointed.",
            "mild_failure": "You forget to reply. The raven comes back every night to ask.",
            "failure": "Your reply card gets lost. The vampires think you ignored them on purpose.",
            "critical_failure": "Your regrets arrive in an envelope that smells of garlic. You didn't even notice.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
