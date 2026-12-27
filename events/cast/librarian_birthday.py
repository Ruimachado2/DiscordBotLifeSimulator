# A fan of the character, the Head Librarian sends a laminated birthday card.

# She can't turn up if the character has already turned her into a frog.
NOT_A_FROG = [
    {
        "event": "ambush_librarians",
        "option": "turn_the_head_librarian_into_a_frog",
        "outcome": "win",
    }
]

EVENT = {
    "id": "cast_librarian_birthday",
    "title": "Many Happy Returns",
    "weight": 2,
    "conditions": {
        "cast": {"librarian": {"min": 2}},
        "flags": ["-wanted_librarians"],
        "not_happened": NOT_A_FROG,
    },
    "description": "A laminated card arrives: 'HAPPY BIRTHDAY. Our records say it is today.' It may or may not be. The records are not to be argued with.\n\nTucked behind it is a voucher: 'ONE (1) FINE, FORGIVEN, OR EQUIVALENT TREAT'.",
    "options": [
        {
            "label": "Celebrate at the library",
            "description": "A silent party.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_librarian_truce",
                                "outcome": "win",
                                "option": "offer_to_volunteer_instead",
                            },
                        ],
                    },
                    "success": "The shelving volunteers turn out in soft shoes. There is cake, cut without a sound, and you are one of theirs.",
                    "failure": "You pull a real cracker. 'And we let you have a trolley,' somebody whispers.",
                },
            ],
            "critical_success": "The librarians mime 'Happy Birthday' in perfect harmony. You have never felt so loved so quietly.",
            "success": "There is cake, cut without a sound, and a party popper that has been carefully disarmed.",
            "mild_success": "There's one biscuit and a candle nobody is allowed to light. It's still nice.",
            "mild_failure": "You laugh out loud. The party pauses until you have quite finished.",
            "failure": "You pull a real cracker. The party is over.",
            "critical_failure": "You light the candle and set off the sprinklers over the local history section.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"librarian": "+1"}},
            "failure_sets": {"cast": {"librarian": "-2"}},
        },
        {
            "label": "Ask for the treat",
            "description": "A voucher is a voucher.",
            "critical_success": "{librarian} hands you a first edition that nobody has wanted since it was printed. A dealer very much wants it.",
            "success": "The treat is a book token and a tenner found in a returned novel. 'Unclaimed,' she whispers.",
            "mild_success": "The treat is the coins from the back of the returns desk drawer.",
            "mild_failure": "The treat is a bookmark. It is a laminated bookmark.",
            "failure": "The voucher expired at noon. She shows you the small print.",
            "critical_failure": "It turns out you have to forgive the library a fine. You pay it, to be polite.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-XS"},
            "failure_sets": {"cast": {"librarian": "-1"}},
        },
        {
            "label": "Send a thank-you note",
            "description": "In your best handwriting.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_librarian_favour",
                                "outcome": "win",
                                "option": "go_and_ask_politely",
                            },
                        ],
                    },
                    "success": "{librarian} files it next to the book you got back from 1994, which is the highest shelf there is.",
                },
            ],
            "critical_success": "{librarian} laminates your note and pins it behind the desk, where it will outlast us all.",
            "success": "{librarian} reads it twice and is seen to smile, according to one unreliable witness.",
            "mild_success": "{librarian} returns it with a gentle correction and a small tick.",
            "mild_failure": "You use glitter. She is still finding it.",
            "failure": "You spell her name wrong. She has a card with the right spelling ready.",
            "critical_failure": "You send a musical card. It plays in the silent reading room for six days.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"librarian": "+2"}},
            "failure_sets": {"cast": {"librarian": "-1"}},
        },
        {
            "label": "Tell her it isn't your birthday",
            "description": "Somebody should correct the records.",
            "critical_success": "{librarian} is thrilled by the accuracy. She amends the file and gives you an extra birthday to make up for it.",
            "success": "{librarian} crosses it out neatly and thanks you for your honesty.",
            "mild_success": "{librarian} says it can be your birthday for filing purposes. You agree.",
            "mild_failure": "{librarian} says you're mistaken. You begin to wonder.",
            "failure": "{librarian} takes the card back. The voucher goes with it.",
            "critical_failure": "{librarian} takes questioning the records very badly and laminates a note about you.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"librarian": "+1"}},
            "failure_sets": {"cast": {"librarian": "-2"}},
        },
    ],
}
