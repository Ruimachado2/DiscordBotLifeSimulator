# The Synchronised Swimming Display

EVENT = {
    "id": "sport_synchronised_swimming_cameo",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Synchronised Swimming Display",
    "description": (
        "You came to the leisure centre for a quiet length. A woman in a sequinned cap has just handed you a nose clip and said 'You're our eighth swimmer, thank goodness.'\n\nThe display starts in four minutes. The music is an old disco song mixed with whale noises."
    ),
    "options": [
        {
            "label": "Go along with it",
            "description": "Smile. Kick. Hope.",
            "critical_success": "You are accidentally brilliant. The team lifts you out of the water to applause and you are offered a place on the squad.",
            "success": "You follow every beat. The crowd on the bench claps and a child asks for your autograph.",
            "mild_success": "You are a half-second behind the others, but it looks deliberate. Somebody calls it modern art.",
            "mild_failure": "You go left while everybody else goes right, and the formation becomes a small pile.",
            "failure": "You swallow a mouthful of the pool and surface coughing, halfway through the finale. The music stops.",
            "critical_failure": "You are lifted too high, let go and land with a splash that soaks the front row. The lifeguard needs a sit down.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "fitness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_aqua_aerobics",
                                "option": "keep_up_with_brenda",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You kept up with Brenda, so this is a rest. You follow every beat and a child asks for your autograph.",
                    "failure": "Halfway through you break into one of Brenda's kicks. You surface coughing and the music stops.",
                },
            ],
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Explain it's a mistake",
            "description": "You are only here for a swim.",
            "critical_success": "The team takes it well and invites you to watch from the front row with a hot chocolate. They all wave at you.",
            "success": "The team understands and finds a replacement. You get a small round of applause for honesty.",
            "mild_success": "They let you go, but you are made to hold the towels. It is a fair compromise.",
            "mild_failure": "Nobody believes you and they say that all the best swimmers are shy.",
            "failure": "The woman in the sequinned cap is quietly devastated. You feel awful for the rest of the day.",
            "critical_failure": "The team tearfully performs a seven-person display in your honour, while you sit in the splash zone.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Hide in the sauna",
            "description": "Wait until it's all over.",
            "critical_success": "You find the sauna empty, sleep like a baby and wake up refreshed, with a free fruit smoothie.",
            "success": "You sit in the heat for twenty minutes and are quietly relaxed when the display ends.",
            "mild_success": "It is too hot and you leave early, but it was better than the pool.",
            "mild_failure": "The sauna is full of the team's coaches, who greet you warmly and start planning your costume.",
            "failure": "You are in the sauna so long you forget to leave. You are sweaty, dizzy and a little embarrassed.",
            "critical_failure": "The sauna door sticks and the display's finale ends with the audience on the other side of the glass, watching you.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M", "health": "+XS"},
        },
        {
            "label": "Take over as choreographer",
            "description": "Ask for the clipboard. Be firm.",
            "critical_success": "You rearrange the whole routine in three minutes and it is the best display in the centre's history. You are given a cap.",
            "success": "You make a few bold changes and the display is cleaner than ever. The team calls you 'Coach'.",
            "mild_success": "Your tweaks help a bit, but the team keeps doing the old routine out of habit.",
            "mild_failure": "Your new routine involves too many spins. Three swimmers feel unwell.",
            "failure": "Nobody takes the clipboard seriously. The team goes on and ignores you completely.",
            "critical_failure": "Your routine includes a human pyramid in a pool. The lifeguard blows the whistle for the first time in eleven years.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M", "stress": "+S"},
        },
        {
            "label": "Lead them in your own moves",
            "description": "Dancing with pool noodles, for eight.",
            "critical_success": "Eight swimmers copy your noodle work in perfect time. The bench stands, weeping, and the county wants you in June.",
            "success": "The moves that stopped Brenda's class obeying her work again. The whale music has never looked better.",
            "mild_success": "Five of them follow you. Three do the old routine at you.",
            "mild_failure": "There is no noodle, and you are lost without it.",
            "failure": "Brenda is on the bench, and she shouts that those are her moves now.",
            "critical_failure": "You whack the captain and the display continues without either of you.",
            "conditions": {
                "happened": [
                    {"event": "swim_aqua_aerobics", "option": "do_your_own_moves", "outcome": "win"}
                ]
            },
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
