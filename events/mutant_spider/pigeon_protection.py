# The Pigeon Protection Racket
# The town's pigeons have heard about the new hero. They want a cut.

EVENT = {
    "id": "spider_pigeon_protection",
    "conditions": {"flags": ["spider_powers"]},
    "title": "The Pigeon Protection Racket",
    "description": (
        "A large, scarred pigeon lands on your windowsill at dawn. Behind "
        "it, forty more line the gutter in silence.\n\n"
        "It drops a breadcrumb on the sill and taps it twice. You somehow "
        "understand. These are your rooftops now, and rooftops have a "
        "price."
    ),
    "options": [
        {
            "label": "Pay them in crusts",
            "description": "A loaf a week keeps the beaks away.",
            "critical_success": "The pigeons are so pleased that they become your lookouts. Every crime in town is reported to you by a cooing informant.",
            "success": "The pigeons accept the bread. Your rooftops are safe, and so is your washing.",
            "mild_success": "They take the bread, but complain about the seeds. You switch to a more expensive loaf.",
            "mild_failure": "They take the bread and decorate your windows anyway. Just a bit. As a reminder.",
            "failure": "The pigeons call your offering an insult and bring their cousins from the station.",
            "critical_failure": "The pigeons take the bread, then your sandwich, then your hat, then the whole bin. They now run your street.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-XS", "stress": "-M"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Fight the boss pigeon on the church roof",
            "description": "One hero, one pigeon, one very steep roof.",
            "critical_success": "You web the boss to the weathervane. The flock bows. You are now the King of Pigeons, which comes with surprisingly few benefits.",
            "success": "After a mighty scrap, the boss pigeon flies off in disgrace. The rooftops are yours.",
            "mild_success": "You win, but you're covered in feathers and something worse. The flock respects you, at a distance.",
            "mild_failure": "The boss pigeon dodges and you slide down the roof into the gutter. The flock laughs, in the way pigeons laugh.",
            "failure": "The pigeons all attack at once. You fall off the church and into the graveyard.",
            "critical_failure": "You slip on the slates, bounce off the bell tower and ring the bell with your face. The whole town hears it.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S", "health": "-S"},
            "failure_effects": {"health": "-XL", "happiness": "-S"},
            "deadly": "Lost a duel with a pigeon on the church roof. The pigeon still visits the grave",
        },
        {
            "label": "Report them to the council",
            "description": "There must be a form for this.",
            "critical_success": "The council sends a falconer. The pigeons sign a peace treaty, in triplicate, and leave forever.",
            "success": "The council puts up spikes on every roof. The pigeons move to the next town and the council remembers your civic spirit.",
            "mild_success": "The council sends a leaflet called 'Living With Pigeons'. Oddly, the pigeons read it and calm down.",
            "mild_failure": "The council asks you to fill in Form P1-GEON. You run out of ink on page nine.",
            "failure": "The council says the pigeons have a valid licence. You are now paying them officially.",
            "critical_failure": "The council fines you for keeping forty unregistered pigeons. They're not yours. Try telling the council that.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "sets": {"rep": {"council": "+1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You are the council. Spikes go up by lunch, and the pigeons move to the next town.",
                    "failure": "The pigeons have a valid licence, and your signature is on it.",
                },
            ],
        },
        {
            "label": "Ignore them",
            "description": "They're only birds. Surely.",
            "critical_success": "The pigeons give up and go and bother a statue instead. You get your windowsill back.",
            "success": "After a week of glaring, the pigeons find someone else to bother.",
            "mild_success": "They leave you alone, mostly. One stays behind to watch you. It sits there every morning, judging.",
            "mild_failure": "Your washing line becomes their meeting place. You stop hanging out washing.",
            "failure": "Your front door is now a white door. It used to be blue.",
            "critical_failure": "The pigeons build a nest in your chimney, your gutters and your hood while you're wearing it. You let them keep the coat and buy another.",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS"},
            "failure_effects": {"happiness": "-M", "money": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_villain_pitch",
                                "option": "turn_him_down_flat",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word is you've seen off a man in a beige cape. After a week of glaring, the pigeons find someone else.",
                    "failure": "The pigeons were talking to a man in beige. Your gate is now a white gate.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_villain_pitch",
                                "option": "fight_him_on_the_gasworks",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word is you've seen off a man in a beige cape. After a week of glaring, the pigeons find someone else.",
                    "failure": "The pigeons were talking to a man in beige. Your gate is now a white gate.",
                },
            ],
        },
    ],
}
