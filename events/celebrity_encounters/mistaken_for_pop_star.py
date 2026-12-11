# You Are Not Kaz Moonbeam

EVENT = {
    "id": "celeb_mistaken_pop_star",
    "title": "You Are Not Kaz Moonbeam",
    "description": (
        "You walk out of the supermarket wearing sunglasses and a "
        "sparkly scarf, and a crowd of 2,000 screaming fans decides you "
        "are global pop star Kaz Moonbeam.\n\n"
        "A limousine pulls up. A man with a headset shoves you inside "
        "and says the stadium show starts in twenty minutes."
    ),
    "options": [
        {
            "label": "Perform the show",
            "description": "How hard can being a pop star be?",
            "success": "You belt out a song you're inventing on the spot called 'Baked Beans of Love'. The crowd goes wild. It tops the charts by Tuesday.",
            "failure": "You forget there's a trapdoor in the stage. You vanish mid-chorus and reappear forty minutes later in the catering tent, holding a sausage roll.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+L", "money": "+XS", "stress": "+M"}
        },
        {
            "label": "Mime and let backup do it",
            "description": "Wave a lot. Point at the crowd.",
            "success": "You flail rhythmically for two hours. Critics call it 'a bold new direction'. You're paid in a cheque with too many zeroes.",
            "failure": "The backing track skips to a recording of someone reading bus timetables. You keep miming anyway. 'The 47 to Little Puddington' becomes the summer's anthem.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"}
        },
        {
            "label": "Tell the truth",
            "description": "'I'm just here for milk.'",
            "success": "The manager panics, then laughs, then gives you VIP tickets and a lift home. The real Kaz signs your milk.",
            "failure": "Nobody believes you. The crowd thinks it's a bit. You are carried to the stage on their shoulders, still holding your milk.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"}
        },
        {
            "label": "Swap places with the real Kaz",
            "description": "She looks tired. She'd love a day off.",
            "success": "The real Kaz Moonbeam spends the day doing your laundry and loving it. You headline the stadium. Everyone wins.",
            "failure": "Kaz loves your normal life so much she won't swap back. She now lives in your flat and your mum likes her more than you.",
            "conditions": {"social": {"min": 55}},
            "checks": {"social": 1},
            "effects": {"money": "+S", "happiness": "+L", "social": "+M", "stress": "+S"}
        }
    ]
}
