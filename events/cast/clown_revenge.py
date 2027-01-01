# The clown holds a grudge (sold on, or a botched exorcism). Its friendly
# side is clown_good_deed.py; a deep grudge leads to clown_showdown.py.

EVENT = {
    "id": "cast_clown_revenge",
    "title": "The Clown Is Back",
    "description": (
        "You open the fridge and {clown} is inside it, holding the milk hostage. "
        "There is a note taped to the butter:\n\n"
        "'You thought you could be rid of me. Every carton in this house is mine now. "
        "Your move.' It is wearing a tiny balaclava."
    ),
    "conditions": {"cast": {"clown": {"max": -1}}},
    "weight": 3,
    "options": [
        {
            "label": "Apologise properly",
            "conduct": "kind",
            "description": "Sit down, make it a cup of tea, say sorry.",
            "critical_success": "You say sorry and mean it. {clown} takes off the balaclava, sniffs, and gives you the milk back. You talk until midnight. It's had a hard life.",
            "success": "{clown} accepts your apology, and the milk, and a custard cream. Things are a lot calmer now.",
            "mild_success": "{clown} accepts the apology, but keeps the semi-skimmed. You can live with that.",
            "mild_failure": "{clown} listens to the whole apology, then pours the milk down the sink, slowly.",
            "failure": "You say sorry, but you laugh at the balaclava halfway through. {clown} will never forgive you for that.",
            "critical_failure": "You apologise for the wrong thing entirely. {clown} hadn't known about that. Now it does.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_clown_birthday",
                                "option": "pretend_you_didn_t_see_the_invitation",
                            }
                        ]
                    },
                    "success": "You say sorry for the birthday, properly this time, with a late cake and a candle. {clown} releases the milk.",
                    "critical_success": "You apologise for missing number 213 and promise never to miss another. {clown} takes off the balaclava and cries one tiny porcelain tear.",
                    "failure": "You apologise for the wrong thing. It was never about the milk. It was about the birthday.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"clown": "+3"}},
            "failure_sets": {"cast": {"clown": "-1"}},
        },
        {
            "label": "Prank it back",
            "description": "Two can play at this.",
            "critical_success": "You fill {clown}'s hat with custard while it sleeps. It wakes up, laughs so hard it nearly falls off the mantelpiece, and calls a truce. Respect.",
            "success": "You hide {clown} in the airing cupboard with a fake moustache on. It finds this very funny, in the end. Maybe you're more alike than you thought.",
            "mild_success": "You glue its hat to its head. {clown} is cross, but you think it's a bit impressed.",
            "mild_failure": "You set up a bucket of water over the door. {clown} sees it coming and swaps it for your shampoo bottle. You walk into it yourself.",
            "failure": "Your prank goes wrong and you end up with custard in your own hair. {clown} films it. It's on the internet by teatime.",
            "critical_failure": "You start a prank war. You are losing the prank war. Your shoes are full of balloons, your bed is full of jelly and your boss has seen everything.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You start a prank war. You are losing the prank war. Your shoes are full of balloons, your bed is full of jelly and the whole street has seen everything.",
                }
            ],
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "sets": {"cast": {"clown": "+1"}},
            "failure_sets": {"cast": {"clown": "-2"}},
        },
        {
            "label": "Lock it in the shed",
            "description": "Next door's shed. Out of sight, out of mind.",
            "critical_success": "You lock {clown} in the shed with a padlock, two bolts and a bag of compost against the door. It's still in there. You think. A peaceful week.",
            "success": "{clown} stays locked in the shed for three whole days. You buy milk. You drink it. Bliss.",
            "mild_success": "{clown} gets out of the shed after a day, but it takes the long way round, and you get a nice lie-in.",
            "mild_failure": "{clown} is back in the fridge by morning. The shed is somehow locked from the inside.",
            "failure": "{clown} escapes the shed and redecorates it in tiny hats. The lawnmower is now wearing a bonnet, and it has never looked happier.",
            "critical_failure": "You trip over the compost bag, lock yourself in the shed, and {clown} pushes the key under the door, just out of reach.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "failure_sets": {"cast": {"clown": "-1"}},
        },
        {
            "label": "Call an exorcist",
            "key": "call_the_exorcist_again",
            "description": "Not one off a lamppost. One with good reviews.",
            "critical_success": "The exorcist is brilliant. One flick of holy water and {clown} gives up, packs its hats into a tiny suitcase and leaves for good.",
            "success": "After a long, loud afternoon, {clown} cracks in half. The fridge is yours again. You are finally, properly free.",
            "mild_success": "The exorcism works. {clown} leaves you a note: 'Fine. Keep your milk.' You never see it again.",
            "mild_failure": "The exorcist gets {clown} out of the fridge, but it moves into the freezer instead, and it's angrier now.",
            "failure": "{clown} talks the exorcist round over a cup of tea. They're friends now. They both look at you, coldly.",
            "critical_failure": "The exorcist runs off screaming, and leaves you the bill. {clown} has written 'NICE TRY' on every carton in the fridge.",
            "checks": {"money": 1, "stress": -1},
            "effects": {"stress": "-M", "money": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"clown": "gone"}},
            "failure_sets": {"cast": {"clown": "-2"}},
            "money_lost": {"critical_failure": -130},
            "critical_failure_effects": {"stress": 25},
        },
    ],
}
