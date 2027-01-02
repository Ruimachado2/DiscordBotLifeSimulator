# The librarians catch up (data/wanted.py). Drawn only while wanted.

EVENT = {
    "id": "ambush_librarians",
    "title": "Shh. We Know",
    "description": (
        "AMBUSH. The corner shop goes quiet. So does the street outside. Three "
        "librarians in soft shoes have appeared between you and the door, and the "
        "tallest one is holding a laminated card with your name on it.\n\n"
        "'Overdue,' she whispers. 'Since 1994.'"
    ),
    "ambush": "librarians",
    "no_tokens": True,
    "options": [
        {
            "label": "Pay the whole fine",
            "description": "The extra charges have been growing for years. There's even a note about the moss.",
            "critical_success": "You pay, and the head librarian is so moved she waives the interest and stamps your hand with a tiny owl. The case is closed.",
            "success": "You pay the fine in full, in coins, while they count it in whispers. The case is closed.",
            "mild_success": "You pay, and they add a small charge for the noise the coins made. The case is closed.",
            "mild_failure": "You pay, but there's also a fee for the 'distress caused to the moss book'. At least the case is closed.",
            "failure": "You pay the fine, the interest and a charge for 'being found out loud'. The case is closed.",
            "critical_failure": "You pay, and they take your library card, your bus pass and your good pen. The case is closed. It's very quiet at home.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"money": "-L", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-wanted_librarians"]},
            "failure_sets": {"flags": ["-wanted_librarians"]},
        },
        {
            "label": "Hand back the moss book",
            "description": "You still have it. It's under the bed. It has grown.",
            "critical_success": "The book comes back in perfect condition and rather healthier than it left. The librarians weep quietly and cancel the fine for good.",
            "success": "You hand over the book, slightly mossy. They check it, nod and take it away. The case is closed.",
            "mild_success": "The book is a bit damp, but they accept it with a long, disappointed stare. The case is closed.",
            "mild_failure": "The moss has taken over the last chapter. They fine you for the chapter and let you keep the moss.",
            "failure": "The book has gone from under your bed. You can't prove it ever existed. They fine you for that too.",
            "critical_failure": "You hand over a book. It is the wrong book. It is, in fact, their reference copy of the fire regulations.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "intelligence": "+XS"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "sets": {"flags": ["-wanted_librarians"]},
        },
        {
            "label": "Hide in the large print section",
            "description": "Nobody ever looks at the large print.",
            "critical_success": "They sweep the building and never think of large print. They leave, baffled. They'll be back.",
            "success": "You stay absolutely still behind a very big book about boats. They go. They'll be back.",
            "mild_success": "One of them sees you, but people are waiting for her. They go. They'll be back.",
            "mild_failure": "You knock over the whole display. They can hear it in the next county.",
            "failure": "They find you. 'Shh,' says the head librarian, and then fines you for the noise.",
            "critical_failure": "You get stuck in the mobile library's door and are driven round the district for two hours.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-M", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_rule_forty_one",
                                "option": "laugh_very_quietly",
                                "outcome": "big_win",
                            },
                        ],
                    },
                    "success": "You have fooled a campsite warden by laughing silently. Librarians are harder, but not a squeak escapes. They go.",
                },
            ],
        },
        {
            "label": "Run through the reference section",
            "description": "There are a lot of reference books. They're big.",
            "critical_success": "You vault the returns trolley, slide under the atlas shelf and burst out into daylight. They can't run in soft shoes. They'll be back.",
            "success": "You escape out of the fire door. A single quiet 'shh' follows you down the street. They'll be back.",
            "mild_success": "You get away, but you leave your coat and a copy of the dictionary behind. They'll be back.",
            "mild_failure": "You get trapped in the biography aisle and have to listen to a very long talk about Napoleon.",
            "failure": "You trip over a stool. They fine you for the stool, then for the shelf.",
            "critical_failure": "You fall down the slot for returned books and land at the bottom wrapped in a map from the 1970s.",
            "checks": {"fitness": 1},
            "money_lost": {"failure": "-S", "mild_success": "-XS"},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-M"},
            "deadly": "Buried under the encyclopaedias while running from the librarians",
        },
        {
            "label": "Tell them the borrower is deceased",
            "description": "You've got the paperwork.",
            "critical_success": "The head librarian stamps RETURNED, DEAD on the card, bows her head and the whole matter is closed for ever.",
            "success": "They consult a whispered rulebook. Debts die with the borrower. The case is closed.",
            "mild_success": "They accept it, with visible doubts, and close the case.",
            "mild_failure": "'You renewed it,' she whispers. 'In February.' They'll be back.",
            "failure": "They fine you for the book, the lie and a memorial bench. They'll be back.",
            "critical_failure": "Librarians keep very good records. They have the certificate saying you're alive again, laminated.",
            "conditions": {"experiences": ["declared_dead"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-wanted_librarians"]},
            "money_lost": {"failure": "-S", "critical_failure": -160},
        },
        {
            "label": "Let Pib get the door",
            "description": "He's been really wanting visitors.",
            "critical_failure": "Pib tells the head librarian where you keep everything, then offers to hold the laminated card while they look.",
            "failure": "Pib invites the head librarian in for tea and shows them your bedroom. They'll be back, and they know the way.",
            "mild_failure": "Pib puts the kettle on. The head librarian stays for three hours and leaves a note of what's still owing.",
            "mild_success": "Pib talks so long about his mum that the head librarian gives up, just to get away. You're no longer wanted.",
            "success": "Pib serves tea so dreadful that the head librarian signs anything to be excused from a second cup. You're no longer wanted.",
            "critical_success": "Pib and the head librarian get on very well and swap addresses. It was all a misunderstanding, apparently. You're no longer wanted.",
            "conditions": {
                "flags": ["demon_haunting"],
            },
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-wanted_librarians"],
            },
        },
        {
            "label": "Turn the head librarian into a frog",
            "description": "It would certainly settle the matter.",
            "critical_failure": "The spell bounces off a shiny button. You're the frog.",
            "failure": "Nothing happens except a smell of pond. They notice what you tried.",
            "mild_failure": "You turn a nearby umbrella stand into a frog. It doesn't help.",
            "mild_success": "The head librarian turns a bit green and hops off home to think. The hunt is over.",
            "success": "One flick and the head librarian is a frog, with no interest in debts. The others whisper 'ribbit' very quietly, to be supportive.",
            "critical_success": "A perfect frog, and a happy one. It thanks you and hops to the pond. The others whisper 'ribbit' very quietly, to be supportive.",
            "conditions": {
                "flags": ["witch_powers"],
                "form": "human",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "sets": {
                "flags": ["-wanted_librarians"],
            },
            "critical_failure_sets": {
                "form": "frog",
            },
            "effects": {
                "happiness": "+M",
                "stress": "-L",
            },
            "failure_effects": {
                "stress": 20,
                "social": "-S",
            },
        },
    ],
}
