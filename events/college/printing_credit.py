# The Printing Credit

EVENT = {
    "id": "college_printing_credit",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "Four Pence of Printing Credit",
    "description": (
        "It is 3 a.m. and your essay is due at nine. The library printer is in a "
        "dim corner, humming gently to itself. You have forty-three pages to print "
        "and four pence of credit.\n\n"
        "A machine beside it sells credit for coins, but it only takes exact "
        "change, and has never been seen to give any back."
    ),
    "options": [
        {
            "label": "Print only the important pages",
            "description": "Edit your essay by sheer panic.",
            "critical_success": "You cut it to eight pages. It is the best thing you've ever written, and you wonder why you bothered with the rest.",
            "success": "The shorter version is sharper than the long one. You hand it in feeling clever.",
            "mild_success": "It's a bit short, but it makes its point, at least in places.",
            "mild_failure": "You cut a vital page by mistake, and the conclusion arrives in a puzzled silence.",
            "failure": "You print the wrong eight pages. They are about a different essay.",
            "critical_failure": "You print eight copies of the bibliography, and the printer looks very pleased with itself.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "intelligence": "-XS"},
        },
        {
            "label": "Beg a stranger for credit",
            "description": "There is a person asleep over a textbook. They look kind.",
            "critical_success": "They wake up, hand over their whole card and say 'good luck' with such sincerity that you tear up a little.",
            "success": "They give you a quid's worth of credit and go back to sleep.",
            "mild_success": "They give you ten pence, a sympathetic look and an apple core.",
            "mild_failure": "They wake up grumpy, and tell you that this is a quiet zone.",
            "failure": "They are not asleep. They are a librarian, and they are very patient about it.",
            "critical_failure": "You wake the entire quiet floor. There is a slow, disapproving round of applause.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Email it and hope",
            "description": "The submission portal is open until nine. Probably.",
            "critical_success": "You send it at 3.04 a.m. and receive an automated reply, which is warm and says 'received'.",
            "success": "It goes through with eight hours to spare, and you sleep like a stone.",
            "mild_success": "It goes through, with a note that your file name is 'essay_final_FINAL2'.",
            "mild_failure": "The portal is slow and you watch the little wheel for forty minutes.",
            "failure": "The portal says 'file too large' in a way that sounds personal.",
            "critical_failure": "The portal crashes. You are told in the morning that your essay is 'in the queue'.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+L", "happiness": "-S"},
        },
        {
            "label": "Write the rest by hand",
            "description": "Medieval, but effective.",
            "critical_success": "Your handwriting is beautiful at 4 a.m., and your lecturer says it reads like a 'confident manuscript'.",
            "success": "Your hand cramps, but it is done, and it has character.",
            "mild_success": "It is mostly legible, and one page has a coffee ring.",
            "mild_failure": "You run out of pen halfway through a sentence and finish it in pencil.",
            "failure": "Your handwriting is, at that hour, mostly just a worried line.",
            "critical_failure": "You hand in a mix of printed, handwritten and what appears to be a doodle of a whale.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
    ],
}
