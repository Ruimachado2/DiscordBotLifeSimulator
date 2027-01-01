# And the Award Goes To... You?

EVENT = {
    "id": "celeb_wrong_award_winner",
    "title": "And the Award Goes To... You?",
    "description": (
        "You've sneaked into the Glitterbowl Film Awards to use the posh "
        "toilets. On your way out, the host, Dame Clementine Fizzwick, "
        "opens a golden envelope and reads out your name.\n\n"
        "You've won Best Supporting Performance for a film called 'The "
        "Lighthouse of Regret'. You have never heard of it. A spotlight "
        "finds you, holding a paper towel."
    ),
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Give a tearful speech",
            "description": "Thank your mum. Thank the toilets.",
            "critical_success": "Your speech is so moving that the whole room stands. The real director casts you in his next film on the spot.",
            "success": "You thank your mum, your dentist and 'the lighthouse itself'. The room weeps. Nobody checks anything.",
            "mild_success": "The speech rambles, but you end it by holding the trophy aloft, and that's what's on the news.",
            "mild_failure": "You thank the wrong people, including a famous actor's ex-wife. Two tables start a row.",
            "failure": "Halfway through, the real winner stands up. Security walk you out, still holding the paper towel.",
            "critical_failure": "You thank everyone, cry, then trip down the stairs into the orchestra pit. The trombonist is livid.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+L", "stress": "+S"},
            "sets": {"flags": ["mood_viral"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Admit you were only using the toilets",
            "conduct": "honest",
            "description": "Honesty is the best policy. Probably.",
            "critical_success": "The audience laughs so much that the clip becomes the most watched in awards history. You're given an honorary award for honesty.",
            "success": "Everyone laughs. Dame Clementine gives you a goodie bag anyway. It has a scented candle and a tiny gold statue of a toilet.",
            "mild_success": "A few people laugh, and the real winner shakes your hand on the way up.",
            "mild_failure": "Nobody laughs. A single cough echoes around the hall for some time.",
            "failure": "You're escorted out, and the posh toilets put up a sign with your face on it saying 'NOT THIS PERSON'.",
            "critical_failure": "It's broadcast to forty countries. In thirty-nine of them you're now known only as 'the toilet one'.",
            "checks": {"stress": -1, "social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Grab the trophy and run",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_pulled_off"]},
                    "success": "Compared with the marrow, this is nothing. You stroll out with it like a professional and it looks magnificent on your mantelpiece.",
                    "failure": "You're rugby-tackled by a famous action star. Mr Throgmorton could have told him to watch the front door.",
                },
                {
                    "conditions": {"flags": ["heist_caught"]},
                    "success": "Second time lucky. No alarm, no whistle, no deckchair. It looks magnificent on your mantelpiece.",
                    "failure": "Security look you up. 'Marrow,' one says to the other, and they both tackle you.",
                },
            ],
            "description": "It's solid gold. Probably.",
            "critical_success": "You escape in a stolen golf buggy. The trophy really is gold, and one small handle you snap off and sell brings in a fortune. Nobody ever comes looking for it.",
            "success": "You get it home. It looks magnificent on your mantelpiece and you tell visitors you were 'very good in the lighthouse film'.",
            "mild_success": "You escape with the trophy, but it's only gold paint over a plastic dolphin.",
            "mild_failure": "You get as far as the red carpet before slipping on it. Very publicly.",
            "failure": "You're rugby-tackled by a famous action star who has always wanted to do that in real life. Your ribs hurt.",
            "critical_failure": "You run straight into a fountain, then through a window, live on the red carpet. The trophy is fine. You are not.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-XS"},
            "critical_success_effects": {"money": 1500},
            "effects": {"happiness": "+L", "money": "+M"},
            "failure_effects": {"health": -20, "stress": 20},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "critical_failure_effects": {"health": -35},
        },
        {
            "label": "Pretend you really were in the film",
            "conduct": "shifty",
            "description": "You were the lighthouse keeper's mysterious friend.",
            "critical_success": "Your interviews are so convincing that the film is re-released with a 'director's cut' that actually includes you.",
            "success": "You do three red-carpet interviews about 'finding the character'. A talent agent hands you her card.",
            "mild_success": "You get through one interview before someone asks a question about the plot.",
            "mild_failure": "You say your character 'loved the sea'. The film is set in a desert. The lighthouse is a metaphor.",
            "failure": "The film's actual cast confront you on live TV. The lighthouse keeper is particularly upset.",
            "critical_failure": "You claim you did all your own stunts. The film has a scene where a man is fired out of a cannon. You're asked to do it again.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S", "stress": "+S"},
        },
    ],
}
