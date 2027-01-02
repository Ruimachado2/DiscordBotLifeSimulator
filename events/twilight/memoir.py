# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   twilight_memoir_signing [twilight/memoir_signing.py]: tell_the_whole_truth, make_it_a_bit_more_exciting on a win (in 5 to 12 days)
# --- End of story links ---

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
            "conduct": "honest",
            "description": "Every disaster, every triumph.",
            "critical_success": "The book is honest, funny and heartbreaking. It sells out in the town bookshop and the library asks for a signed copy.",
            "success": "It's all there, the good and the ridiculous. Reading it back, you realise it's been quite a life.",
            "mild_success": "The book is honest, if a bit long. Your family read the chapters they're in and nothing else.",
            "mild_failure": "Writing it all down brings back things you'd rather forget. You stop at chapter four.",
            "failure": "The truth upsets three relatives and the man from the chip shop.",
            "critical_failure": "The book comes out and everyone you've ever known reads it at once. Nobody is speaking to you, including the chip shop man.",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_pulled_off"]},
                    "critical_success": "The marrow chapter alone sells out the town bookshop. The judge who lost it asks for a signed copy, coldly.",
                    "success": "It's all there, the good, the ridiculous and the marrow. Reading it back, you realise it's been quite a life.",
                    "mild_failure": "You get to the marrow chapter, worry that the police might read it and stop there.",
                    "failure": "The truth about the marrow upsets the flower show committee and the man from the chip shop.",
                },
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "It's all there, including your time on the council. Reading it back, you realise it's been quite a life.",
                    "critical_success": "Your council years are a sensation. The library asks for a signed copy and the planning committee asks for a lawyer.",
                    "failure": "The chapter on what really happened on the planning committee upsets three councillors and the man from the chip shop.",
                },
            ],
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["bucket_memoir"]},
            "money_gained": {"critical_success": "+S"},
            "critical_failure_effects": {"social": "=0"},
        },
        {
            "label": "Make it a bit more exciting",
            "description": "A spy plot here, a dragon there.",
            "critical_success": "Half of it is made up and it's a bestseller. A film company wants the dragon chapter.",
            "success": "The book is thrilling and almost a quarter true. The publisher calls it 'brave'.",
            "mild_success": "The book is fun, but your little brother writes to the paper to say you were never in the SAS.",
            "mild_failure": "The publisher puts it with the made-up stories. You're quietly furious about the dragon.",
            "failure": "Nobody believes a word of it, including the true parts.",
            "critical_failure": "A real spy agency writes asking how you know about chapter nine. You don't. Nobody believes that either.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You did see the world, so the spy chapters have very convincing train timetables. The publisher calls it 'brave'.",
                    "critical_success": "Your travel notes make the made-up bits sound true. It's a bestseller, and a hostel in Peru writes to complain.",
                    "failure": "Nobody believes a word of it, including the photos from your travels.",
                },
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "sets": {"flags": ["bucket_memoir"]},
        },
        {
            "label": "Write about only the good bits",
            "description": "A short book.",
            "critical_success": "It's a slim, warm little book that makes everyone who reads it phone their mum.",
            "success": "A lovely book about the happy days. You read it in bed and smile.",
            "mild_success": "It's quite short. The publisher fills it up with photos of your garden.",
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
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"social": -30},
        },
    ],
}
