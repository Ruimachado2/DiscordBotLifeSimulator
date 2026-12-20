# The Automatic Apology Machine

EVENT = {
    "id": "invent_apology_button",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Automatic Apology Machine",
    "description": (
        "You've built a box with one big red button. Press it and a calm voice says 'I am "
        "terribly sorry about that' in a range of accents. It was meant to save time on "
        "awkward moments.\n\n"
        "It has three settings: 'Mild', 'Grovelling' and 'Mum'. You haven't dared try 'Mum'."
    ),
    "options": [
        {
            "label": "Test it on a real argument",
            "description": "Press the button mid-row. Brave or foolish.",
            "critical_success": "The voice is so sincere that everyone present apologises to each other, and then to the box. It's the nicest row you've ever had.",
            "success": "The row stops dead. Someone says 'well, that was a bit much' and the matter is dropped. You're a genius.",
            "mild_success": "The row calms down, but people say the apology sounded a bit like a satnav. It counts, sort of.",
            "mild_failure": "The box apologises to the wrong person and you spend an hour clearing that up.",
            "failure": "It says 'I am terribly sorry' in the middle of the other person's sentence. They are not soothed.",
            "critical_failure": "The 'Mum' setting activates by itself. Everyone is silent, and then everyone goes home.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Sell it at the market",
            "description": "Everybody needs a good apology.",
            "critical_success": "A queue forms. A florist buys five, a plumber buys ten, and one man asks for a bulk discount 'for his in-laws'.",
            "success": "You sell a dozen by lunchtime. Customers say it's the most useful thing they've ever bought.",
            "mild_success": "A few sell, mostly to people who feel they owe someone a call. It's a start.",
            "mild_failure": "People like it but want to try it first. You spend all day apologising on demand for free.",
            "failure": "A customer returns one saying it did not work on their wife. Their wife is behind them, and she's holding the receipt.",
            "critical_failure": "A trader complains that the box said sorry to him, and he is not sorry. There's a scuffle with a pie stall.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "social": "+XS"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Add a new setting",
            "description": "'Sort of sorry, but you started it.'",
            "critical_success": "The new setting is perfect. You use it on three people at once and each of them believes it was for them.",
            "success": "The new setting works well. It is very, very petty, and you are proud of it.",
            "mild_success": "It half works. The box says 'sort of sorry' and then a pause that goes on a bit long.",
            "mild_failure": "You wire the new setting to the old one. Now 'Grovelling' is also a bit smug.",
            "failure": "A wire crosses and the box announces 'you started it' very loudly in the library.",
            "critical_failure": "The box now says 'you started it' at random times, mostly at the dentist's. You're asked to leave.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Use it to apologise to your mum",
            "description": "A sincere one. By hand. With the box in the car.",
            "critical_success": "She's so moved that she forgives everything since 2009 and sends you home with a lasagne.",
            "success": "She laughs, hugs you and says the box is 'a bit much', but takes the apology anyway.",
            "mild_success": "She accepts, but would like to know why you needed a machine for it. You make tea.",
            "mild_failure": "She says the box has the wrong accent. You'll hear about it.",
            "failure": "She presses the 'Mum' setting out of curiosity. Nobody speaks for a long time.",
            "critical_failure": "The box apologises to her about things you hadn't known you'd done. She has a list.",
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
