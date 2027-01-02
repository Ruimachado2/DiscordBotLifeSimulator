# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_pamela_rematch [sports_and_competitions/pamela_rematch.py]: flick_with_confidence, psych_out_pamela on a win (in 6 to 16 days)
# --- End of story links ---

# The Tiddlywinks Nationals

EVENT = {
    "id": "sport_tiddlywinks_nationals",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Tiddlywinks Nationals",
    "description": (
        "You entered the village tiddlywinks tournament for fun. It turns out the village has been training since March. There are sports psychologists. A man in the front row is stretching his thumbs.\n\nYou are in the quarter-final against a retired vicar named Pamela, who has not blinked in four minutes."
    ),
    "options": [
        {
            "label": "Flick with confidence",
            "description": "Wrist action. Pure instinct.",
            "critical_success": "Your counter sails across the table, lands in the pot and bounces out into the vicar's tea. Pamela gives up with a small bow. You are crowned champion and given a very small trophy.",
            "success": "A flawless shot sinks three counters at once. The crowd gasps politely and you win the match.",
            "mild_success": "You only just win the quarter-final, by one counter. Nobody cheers, but a man nods at you with great respect.",
            "mild_failure": "Your counter flies off the table and into a trifle. You lose a point and a lot of dignity.",
            "failure": "You flick too hard and the counter hits the vicar's glasses. She says nothing, but you are knocked out in the next round.",
            "critical_failure": "Your counter flies across the hall and knocks over the tombola. You are banned from the hall for the rest of the season.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S", "stress": "+XS"},
        },
        {
            "label": "Try to scare Pamela",
            "key": "psych_out_pamela",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "job_human_scarecrow",
                                "option": "stand_perfectly_still",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You once stood in a cornfield from dawn to dusk without moving. Pamela lasts four minutes.",
                    "mild_success": "You act just like a scarecrow. Pamela looks away first, possibly to check for crows.",
                    "failure": "You go so still that the referee rules you've retired and gives Pamela the match.",
                }
            ],
            "description": "Stare back. Do not blink first.",
            "critical_success": "Pamela blinks after ten minutes, whispers 'well played' and hands you her lucky counter. The crowd goes quiet with awe.",
            "success": "You hold the stare until Pamela's eye twitches. She misses her shot and you take the match.",
            "mild_success": "Pamela looks away first, but only to check the clock. You take the win anyway.",
            "mild_failure": "You blink first. Pamela says nothing, which is worse.",
            "failure": "Your eyes water badly and you can't see the table. Pamela wins while you are wiping your face.",
            "critical_failure": "You stare so hard you forget to play. The referee has to ask if you are all right and the whole village hears it.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-S", "social": "+S"},
        },
        {
            "label": "Bribe the referee with cake",
            "description": "A Victoria sponge, delivered discreetly.",
            "critical_success": "The referee loves the cake so much she simply declares you the winner and asks for the recipe. Everyone claps and nobody asks questions.",
            "success": "The referee is suddenly very generous with her rulings. You only just win and she goes home with a lunchbox.",
            "mild_success": "The cake helps a little. You win the point and the referee asks if there is a second slice.",
            "mild_failure": "The referee eats the cake, thanks you and rules against you anyway. At least it was a good cake.",
            "failure": "The referee reports you for bribery and you are disqualified. The cake is confiscated as evidence and eaten by the committee.",
            "critical_failure": "The cake is a fruit cake, not a Victoria sponge. The referee is allergic to fruit and the match is stopped, with lots of apologies and cold cloths.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "-XS"},
        },
        {
            "label": "Withdraw gracefully",
            "description": "Claim a thumb injury.",
            "critical_success": "Your fake thumb injury is so convincing that the whole hall sends flowers. You are given a standing ovation for bravery.",
            "success": "You limp away to polite applause. A woman gives you an ice pack and a biscuit.",
            "mild_success": "You leave early and enjoy a quiet cup of tea. It is nice not to be competitive.",
            "mild_failure": "You forget which thumb was injured and use the wrong one to wave goodbye. Pamela raises an eyebrow.",
            "failure": "The first-aider insists on bandaging your thumb. It takes forty minutes and an audience.",
            "critical_failure": "The first-aider bandages the wrong thumb and then the vicar says a short prayer for you. You are the village's brave little thumb for weeks.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Flick with a juggler's fingers",
            "description": "You've kept more than this in the air.",
            "conditions": {"experiences": ["juggling"]},
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure": "You flick three at once, from habit. All three hit Pamela.",
            "failure": "You try to catch your own winker in mid-air. This is, it turns out, not allowed.",
            "mild_failure": "Your fingers want to throw, not flick. A counter goes in the tea urn.",
            "mild_success": "A tidy, clever shot takes the match by one.",
            "success": "Your fingers have handled worse than plastic discs. Pamela watches three counters drop in and nods.",
            "critical_success": "You pot every counter in one turn. The man in the front row stops stretching his thumbs for ever.",
        },
    ],
}
