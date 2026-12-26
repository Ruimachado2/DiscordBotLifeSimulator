# Writing the Memoir
# Old age: putting a whole life on paper. A good book ticks off a
# bucket-list dream.

EVENT = {
    "id": "twilight_memoir",
    "stages": ["senior"],
    "weight": 2,
    "once": True,
    "title": "The Memoir",
    "description": (
        "A small publisher writes to say they're collecting the life stories "
        'of "local characters". You\'re not sure whether to be flattered. '
        "There's a typewriter in the loft and a whole life in your head.\n\n"
        "How much of the truth goes in?"
    ),
    "options": [
        {
            "label": "Tell the whole truth",
            "description": "Every disaster, every triumph.",
            "critical_success": "The book is honest, funny and heartbreaking. It sells out in the town bookshop and the library asks for a signed copy.",
            "success": "It's all there, the good and the ridiculous. Reading it back, you realise it's been quite a life.",
            "mild_success": "The book is honest, if a bit long. Your family read the chapters they're in and nothing else.",
            "mild_failure": "Writing it all down brings back things you'd rather forget. You stop at chapter four.",
            "failure": "The truth upsets three relatives and the man from the chip shop.",
            "critical_failure": "The book comes out and everyone you've ever known reads it at once. Nobody is speaking to you, including the chip shop man.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["bucket_memoir"]},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Make it a bit more exciting",
            "description": "A spy plot here, a dragon there.",
            "critical_success": "Half of it is made up and it's a bestseller. A film company wants the dragon chapter.",
            "success": "The book is thrilling and almost a quarter true. The publisher calls it 'brave'.",
            "mild_success": "The book is fun, but your little brother writes to the paper to say you were never in the SAS.",
            "mild_failure": "The publisher files it under fiction. You're quietly furious about the dragon.",
            "failure": "Nobody believes a word of it, including the true parts.",
            "critical_failure": "A real spy agency writes asking how you know about chapter nine. You don't. Nobody believes that either.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "sets": {"flags": ["bucket_memoir"]},
        },
        {
            "label": "Write about only the good bits",
            "description": "A short book.",
            "critical_success": "It's a slim, warm little book that makes everyone who reads it phone their mum.",
            "success": "A lovely book about the happy days. You read it in bed and smile.",
            "mild_success": "It's quite short. The publisher pads it out with photos of your garden.",
            "mild_failure": "Without the disasters, there's not much of a story. The book is twelve pages long.",
            "failure": "The publisher returns it with a note: 'Where's the bit with the goat?'",
            "critical_failure": "The publisher prints it with the wrong cover: someone else's face. They're much better-looking. People think they wrote it.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Say no",
            "description": "Some stories are better told down the pub.",
            "critical_success": "You tell the stories down the pub instead. The landlord gives you free drinks on Thursdays for life.",
            "success": "You write back politely. Your life is your own business.",
            "mild_success": "You say no, but tell the best bits to the postie, who seems happy enough.",
            "mild_failure": "The publisher gets someone else to write about you. They get it all wrong.",
            "failure": "The unofficial biography calls you 'a minor local eccentric'. It's on display in the library.",
            "critical_failure": "The unofficial biography is a hit. In it you are a cat burglar. Neighbours lock their windows when you walk past.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
