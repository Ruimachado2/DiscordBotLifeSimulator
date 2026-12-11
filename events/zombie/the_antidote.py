# The Antidote

EVENT = {
    "id": "zombie_antidote",
    "forms": ["zombie"],
    "weight": 2,
    "title": "The Antidote",
    "description": (
        "Your left ear fell off this morning. You're running out of "
        "plasters. It's time to find a cure before there's nothing left "
        "to cure.\n\n"
        "There are rumours of an antidote: in a laboratory, in a "
        "grandmother's recipe book, and at the bottom of a pub quiz prize."
    ),
    "options": [
        {
            "label": "Break into the laboratory",
            "description": "Science got you into this.",
            "success": "You find a glowing green vial labelled 'ANTIDOTE (DO NOT DRINK)'. You drink it. Your heart starts beating again.",
            "failure": "You set off every alarm and leave behind a finger. They'll be able to identify you.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"health": "+L", "happiness": "+L"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "sets": {"form": "human"}
        },
        {
            "label": "Try Grandma's soup",
            "description": "It cures everything else.",
            "success": "Grandma's soup brings you back to life. She is not surprised. 'Same thing happened to your grandfather,' she says.",
            "failure": "The soup is delicious but you're still dead. Grandma gives you a second bowl anyway.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"health": "+M", "stress": "-S"},
            "sets": {"form": "human"}
        },
        {
            "label": "Win the pub quiz",
            "description": "First prize is an antidote. Obviously.",
            "success": "You answer the final question about 1980s snooker champions and win the antidote. Life returns with a sneeze.",
            "failure": "You come second. The prize is a meat raffle. You're very tempted.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"intelligence": "-S"},
            "sets": {"form": "human"}
        },
        {
            "label": "Stay a zombie",
            "description": "No stress. No sleep. Who needs ears?",
            "success": "You decide to enjoy your undeath. You start a zombie walking club. It's very, very slow.",
            "failure": "Your nose falls off at the café. A waiter brings it back on a little plate.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"}
        }
    ]
}
