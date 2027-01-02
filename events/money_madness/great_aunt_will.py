# Great-Aunt Hortensia's Will

EVENT = {
    "id": "money_great_aunt_will",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Great-Aunt Hortensia's Will",
    "description": (
        "A lawyer writes to say that Hortensia, a great-aunt you never met, has left you all her money, on one condition. You must do one of the tasks in her will while her parrot, Admiral Squawk, watches.\n\nThe Admiral is here now, sitting on the lawyer's head. He seems very strict."
    ),
    "options": [
        {
            "label": "Recite her favourite poem",
            "description": "It's forty verses about a teapot.",
            "critical_success": "You recite it perfectly and with real feeling. Admiral Squawk weeps. The full fortune is yours.",
            "success": "You get through all forty verses. The Admiral nods. You inherit a handsome sum.",
            "mild_success": "You stumble on verse twenty-nine but recover. The Admiral allows a partial inheritance.",
            "mild_failure": "You forget the teapot's name. The Admiral squawks 'DISGRACE' and grants you only her slippers.",
            "failure": "You mix it up with a children's rhyme. The Admiral is so disgusted that he bites the lawyer. You get nothing.",
            "critical_failure": "You say it so badly that the lawyer faints and all the money goes to the parrot.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+L", "intelligence": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Win the parrot's friendship",
            "description": "He's the real judge here.",
            "critical_success": "The Admiral decides you're family. He moves in, and the fortune comes with him, in his cage, under the newspaper.",
            "success": "The Admiral likes you and says you deserve the money. A good sum is yours, and so is the Admiral.",
            "mild_success": "The Admiral likes you a bit. You get a small share and he lets you scratch his head, once. He moves in anyway.",
            "mild_failure": "The Admiral pecks your ear and says a word you didn't know parrots knew.",
            "failure": "The Admiral tells the solicitor all your secrets. You don't know how he knows them.",
            "critical_failure": "The Admiral challenges you to a staring contest. You blink. He inherits the lot, and asks you to see yourself out.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+M", "social": "+S"},
            "sets": {"pets": "+1"},
        },
        {
            "label": "Refuse the silly conditions",
            "description": "You never even met her.",
            "critical_success": "There is a hidden rule: anyone who refuses the tasks gets everything, 'for having some sense'. Hortensia was clever.",
            "success": "The lawyer sighs and gives you a small 'sensible person' payment. The Admiral respects your courage.",
            "mild_success": "You walk away with your dignity and one of Hortensia's lovely teacups.",
            "mild_failure": "The money goes to a distant cousin who sends you a very proud postcard.",
            "failure": "The money goes to a home for cats. The cats send you a very proud postcard too.",
            "critical_failure": "Admiral Squawk follows you home and lives in your tree, shouting 'COWARD' every morning.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"},
        },
    ],
}
