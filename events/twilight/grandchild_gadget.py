# The Gadget from Next Door

EVENT = {
    "id": "twilight_grandchild_gadget",
    "stages": ["senior"],
    "weight": 1,
    "title": "The Gadget from Next Door",
    "description": (
        "The children next door have bought you a smart speaker for your birthday. "
        "It is a small, glowing tube and it keeps saying it didn't quite "
        "catch that.\n\n"
        '"Just ask it anything," they say, and leave very quickly for a '
        "game of football."
    ),
    "options": [
        {
            "label": "Ask it for the weather",
            "description": "A sensible first question.",
            "critical_success": "It gives you the forecast, the pollen count and a joke about umbrellas. You have never felt so modern.",
            "success": "It tells you it will rain by four. You take the washing in and feel smug.",
            "mild_success": "It gives you the weather for a town in Australia. You enjoy it anyway.",
            "mild_failure": "It plays a song called 'Rain' and refuses to say more.",
            "failure": "It tells you it's twenty-four degrees. It is, in fact, snowing.",
            "critical_failure": "It cheerfully orders you an umbrella, a second umbrella and a small tent.",
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "The toaster and the speaker have a quick word, then tell you rain by four. You take the washing in and feel looked after.",
                    "critical_success": "The toaster tells the speaker everything about how you like things. It gives you the weather, the bus times and a warm crumpet reminder.",
                    "mild_failure": "The toaster gets jealous and talks over it. You learn that it will be either rainy or crumpets.",
                    "failure": "The toaster tells it you like surprises. It says twenty-four degrees. It is snowing.",
                },
            ],
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Shout at it until it works",
            "description": "It's how you fixed the old telly.",
            "critical_success": "It is so startled by your tone that it works perfectly from then on. The whole street calls you the speaker whisperer.",
            "success": "After three shouts it plays your favourite tune. It sounds slightly nervous.",
            "mild_success": "It plays a tune, though not the one you asked for. You hum along.",
            "mild_failure": "It says it's sorry you feel that way and offers a breathing exercise.",
            "failure": "It begins a calming meditation for you at full volume.",
            "critical_failure": "It calls next door to report an 'upset person'. The children are back in ten minutes with worried faces.",
            "text_variants": [
                {
                    "conditions": {"flags": ["war_peace"]},
                    "success": "After three shouts it replies in the voice of a very polite alien and plays your favourite tune, with compliments from Cherry Close.",
                    "failure": "It announces that shouting breaches the peace treaty and begins a calming meditation at full volume.",
                    "critical_failure": "It files a formal complaint with Znarf, who arrives with a clipboard to mediate between you and your own speaker.",
                },
            ],
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask the children to explain",
            "key": "ask_the_grandchildren_to_explain",
            "description": "They love being useful.",
            "critical_success": "They spend a golden afternoon showing you everything. You learn a lot and it turns into a lovely day.",
            "success": "They show you how to play the radio and set a timer for the tea. You feel quite clever.",
            "mild_success": "They show you a few commands and then get distracted by the biscuits.",
            "mild_failure": "They explain it all very fast, using words you have to look up.",
            "failure": "They tap at it for a while, give up and tell you it's 'probably the Wi-Fi'.",
            "critical_failure": "They teach you a command that sets off every alarm in the house. A nearby dog is deeply hurt.",
            "text_variants": [
                {
                    "conditions": {"flags": ["bucket_tattoo"]},
                    "success": "They spot the tattoo, decide you're the coolest grandparent alive and happily set up everything, twice.",
                    "mild_success": "They show you the radio, mostly while asking whether the tattoo hurt.",
                    "failure": "They spend the whole visit photographing your tattoo and say the speaker is 'probably the Wi-Fi'.",
                },
            ],
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put it in a drawer",
            "description": "Politely, of course.",
            "critical_success": "You put it in the drawer and forget about it. Months later it plays a surprise birthday song you can't remember asking for.",
            "success": "The drawer is quiet and so is the house. A good arrangement.",
            "mild_success": "It stays in the drawer, though you hear it mumble sometimes.",
            "mild_failure": "The children spot an empty shelf and ask pointed questions.",
            "failure": "It starts playing from the drawer at three in the morning and you have to get up.",
            "critical_failure": "It orders a surprise delivery from inside the drawer. A man arrives with a very large parcel.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
