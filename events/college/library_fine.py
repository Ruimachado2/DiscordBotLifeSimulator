# The Library Fine from 1994

EVENT = {
    "id": "college_library_fine",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Library Fine from 1994",
    "description": (
        "The university library has written to you about an overdue book: "
        "'Moss: A Very Long History', borrowed in 1994. You weren't born in "
        "1994. The library doesn't care.\n\n"
        "The fine is now in the thousands. Two librarians in long coats are "
        "waiting outside your door. One is holding a date stamp like a weapon."
    ),
    "options": [
        {
            "label": "Argue that you weren't born yet",
            "description": "It's a strong point.",
            "critical_success": "The head librarian checks the records, apologises, and gives you lifetime borrowing rights and a biscuit.",
            "success": "The librarians accept your birth certificate. The fine is cancelled, grudgingly.",
            "mild_success": "They halve the fine, 'as a gesture'.",
            "mild_failure": "They say that's 'no excuse'. They've fined dead people before.",
            "failure": "They add a fine for arguing. In the library. Even though you're outside.",
            "critical_failure": "They decide you're a time traveller and fine you for every book borrowed in the future too.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_printing_credit",
                                "option": "beg_a_stranger_for_credit",
                                "outcome": "failure",
                            },
                        ],
                    },
                    "success": "One of the librarians is the patient one from 3 a.m. at the printer. She vouches for you and the fine vanishes.",
                    "mild_success": "The librarian from the printer corner remembers you, and only adds a small fee for arguing.",
                    "failure": "The librarian from the printer corner remembers you too. She has been very patient. She is now finished.",
                },
            ],
        },
        {
            "label": "Find the book",
            "description": "It must be somewhere.",
            "critical_success": "You find it in a charity shop, along with a fifty-pound note being used as a bookmark.",
            "success": "You track it down in a neighbour's loft. The librarians weep with relief.",
            "mild_success": "You find a different book about moss. They accept it, with suspicion.",
            "mild_failure": "You find it, but it's been used to prop up a wobbly table since 1996. It's now flat.",
            "failure": "You spend a week searching and find only moss, which is ironic.",
            "critical_failure": "You find it in the library's own basement, where it attacks you. It has teeth now.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S", "academics": "+S"},
            "failure_effects": {"stress": "+M", "academics": "-S"},
            "money_gained": {"critical_success": 50},
        },
        {
            "label": "Pay the fine",
            "description": "Just make it go away.",
            "critical_success": "The librarians are so shocked anyone has paid that they refund you and name a reading room after you.",
            "success": "Paid. The librarians nod and melt back into the shadows.",
            "mild_success": "You pay, but they also want the book back. The search continues.",
            "mild_failure": "You pay, and a second letter arrives about 'Moss: Part Two'.",
            "failure": "Your payment bounces because the amount has gone up while you were typing.",
            "critical_failure": "You pay the fine, and the library mistakes it for a donation. Now you're on their fundraising list forever.",
            "checks": {"money": 1},
            "difficulty": "easy",
            "effects": {"stress": "-L", "money": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Go on the run",
            "description": "Grow a beard. Change your name. Never read again.",
            "critical_success": "You escape so cleverly that the librarians put up a 'Wanted' poster that makes you look rather dashing. They never stop looking, though.",
            "success": "You lie low for a week. The librarians lose interest and go after someone with a DVD. They write your name in the little book, in pencil, for later.",
            "mild_success": "They lose your trail, but now you're nervous every time someone says 'shh'.",
            "mild_failure": "They find you in the canteen. They're very quiet about it, which is worse.",
            "failure": "They catch you with the date stamp. You now have 'OVERDUE' on your forehead.",
            "critical_failure": "They chase you through the stacks and you hide in the moss section. The moss closes over you.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Hunted down by librarians over a book about moss",
            "sets": {"flags": ["wanted_librarians"]},
        },
    ],
}
