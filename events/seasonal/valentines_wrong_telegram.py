# The Singing Telegram

EVENT = {
    "id": "season_valentines_wrong_telegram",
    "season": "valentines",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Singing Telegram",
    "description": (
        "A man in a tuxedo and a rubber glove stands on your doorstep with a keyboard. "
        "He clears his throat and begins a very long song about someone called Penelope.\n\n"
        "You are not Penelope. Penelope used to live here. The song has seven verses."
    ),
    "options": [
        {
            "label": "Let him finish",
            "description": "It would be rude to stop him.",
            "critical_success": "By verse seven the whole street is at their windows, applauding. He's so moved he gives you a free keyboard lesson and a card for his next gig.",
            "success": "The song is beautiful and you cry a little. He bows, hands you a rose 'for the trouble' and leaves.",
            "mild_success": "It's a decent song with a surprising change of tune in the middle. You feel oddly flattered for Penelope.",
            "mild_failure": "The song goes on for twenty minutes and ends with the words 'and she never knew'. You're left feeling terribly sorry for him.",
            "failure": "Halfway through he realises the mistake, apologises, then starts again from the top to 'make it count'.",
            "critical_failure": "A neighbour films the whole thing and posts it as 'Wrong Person Gets Love Song'. It's you. You are the wrong person.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tell him Penelope moved",
            "description": "Point him at the right house.",
            "critical_success": "You know exactly where Penelope lives. He sprints off, you hear a cheer in the distance and he sends you a postcard of thanks.",
            "success": "You give him the new address and he thanks you with an extra chorus, which you politely accept.",
            "mild_success": "You remember where Penelope went, roughly. He sets off in the right direction, singing as he goes.",
            "mild_failure": "You send him to the wrong Penelope. You hear a distant scream. It's probably fine.",
            "failure": "You can't remember the address and say 'ish'. He writes 'ish' down and starts a new song about it.",
            "critical_failure": "You send him to a house that turns out to be the council's planning office. He sings to a very confused clerk.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Sing back",
            "description": "A duet. Why not.",
            "critical_success": "Your harmony is shockingly good. He hands you his card and asks if you've ever thought about doing weddings.",
            "success": "You sing the chorus at the top of your voice and the duet is a triumph. The street cheers and a window opens to join in.",
            "mild_success": "You know about half the words. He sings loudly over your mistakes and it goes fine.",
            "mild_failure": "You get the key wrong. He winces, you wince, and the dog next door howls the harmony.",
            "failure": "You sing so badly that a car alarm joins in. The tuxedo man gently closes his keyboard lid.",
            "critical_failure": "You sing so loudly you crack something in your throat. You're whispering for the rest of the week.",
            "text_variants": [
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "success": "The man recognises the voice from your record. The duet is a triumph and the street whoops.",
                    "critical_success": "He drops the keyboard and asks for your autograph, on the rubber glove. Penelope is forgotten.",
                    "failure": "Your voice is not what it was on the album. The tuxedo man gently closes his keyboard lid.",
                },
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Hide in the kitchen",
            "description": "Pretend nobody is in.",
            "critical_success": "He sings to the empty hall, then gives up and leaves a lovely card and a chocolate in the letterbox. For you. Somehow.",
            "success": "After two verses he leaves. You make a very quiet cup of tea and feel clever.",
            "mild_success": "He sings on while you eat toast silently in the kitchen. It's a bit like having a free radio.",
            "mild_failure": "You can hear every word through the wall and it's too sweet. You feel guilty for the rest of the day.",
            "failure": "He spots you through the glass and keeps singing, now with eye contact. You can't leave.",
            "critical_failure": "He sings, you freeze, and the kettle screams. He thinks it's an encore and starts again.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
        },
    ],
}
