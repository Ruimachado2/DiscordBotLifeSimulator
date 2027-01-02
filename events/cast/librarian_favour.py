# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_librarian_the_borrower [cast/librarian_the_borrower.py]: go_and_ask_politely on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

# The Head Librarian calls in a favour.

# She can't turn up if the character has already turned her into a frog.
NOT_A_FROG = [
    {
        "event": "ambush_librarians",
        "option": "turn_the_head_librarian_into_a_frog",
        "outcome": "win",
    }
]

EVENT = {
    "id": "cast_librarian_favour",
    "title": "A Favour, Overdue",
    "weight": 2,
    "conditions": {
        "cast": {"librarian": "met"},
        "flags": ["-wanted_librarians"],
        "not_happened": NOT_A_FROG,
    },
    "description": "A laminated card has been slid under the door: 'A FAVOUR IS NOW DUE.'\n\n{librarian} is waiting outside. A book has been out since 1994, she whispers, and the borrower will only hand it to someone who isn't a librarian.",
    "options": [
        {
            "label": "Go and ask politely",
            "description": "Just a knock and a smile.",
            "critical_success": "The borrower bursts into tears, hands over the book and thanks you for ending it. {librarian} is, for once, speechless rather than quiet.",
            "success": "You come back with the book and a slice of cake. {librarian} is deeply satisfied.",
            "mild_success": "You get the book, minus its cover. {librarian} says she has seen worse.",
            "mild_failure": "You get a very long story about 1994 and no book.",
            "failure": "The borrower shuts the door on your foot. {librarian} makes a small note.",
            "critical_failure": "You come away having borrowed the book yourself. The fine is now partly yours to explain.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"librarian": "+2"}},
            "failure_sets": {"cast": {"librarian": "-1"}},
        },
        {
            "label": "Creep in and retrieve it",
            "description": "Borrow some soft shoes.",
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
                    "success": "You learnt to push a trolley without a squeak, and it pays off. You glide past the borrower and lift the book.",
                    "failure": "All that silent shelving, and you still meet the vase on the way out. You pay for it.",
                },
            ],
            "critical_success": "In and out without a creak. {librarian} offers you a job on the spot, then thinks better of saying it aloud.",
            "success": "You glide past the sleeping borrower and lift the book. Very professional.",
            "mild_success": "You get the book and leave one sock behind.",
            "mild_failure": "A floorboard goes. You hide behind a curtain for two hours and come home without it.",
            "failure": "You're caught, and have to pay for the vase you met on the way out.",
            "critical_failure": "You set off every wind chime in the house. You pay for the window and {librarian} denies all knowledge.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20, "health": "-XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "sets": {"cast": {"librarian": "+2"}},
            "failure_sets": {"cast": {"librarian": "-1"}},
        },
        {
            "label": "Send a very strict card",
            "key": "send_a_sternly_worded_card",
            "description": "Laminate it yourself.",
            "critical_success": "Your card is so fearsome that the book arrives within the hour, with flowers. {librarian} keeps a copy to study.",
            "success": "The book turns up on the step by morning. {librarian} approves of your lamination.",
            "mild_success": "The book comes back through the post, a page short.",
            "mild_failure": "The borrower sends your card back with the spelling corrected.",
            "failure": "The card melts in the machine. {librarian} can smell it from the street.",
            "critical_failure": "The borrower reports you for threatening behaviour. {librarian} has never heard of you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "sets": {"cast": {"librarian": "+1"}},
            "failure_sets": {"cast": {"librarian": "-1"}},
        },
        {
            "label": "Say you don't owe her anything",
            "description": "Stand your ground. Softly.",
            "critical_success": "{librarian} checks the card, finds she is wrong and apologises. Nobody has ever seen this. She owes you now.",
            "success": "{librarian} considers it and takes back the card without being upset.",
            "mild_success": "{librarian} lets it go this time. 'This time,' she whispers, twice.",
            "mild_failure": "{librarian} says nothing and simply stands there until bedtime.",
            "failure": "{librarian} stamps something with real force. It's near your name.",
            "critical_failure": "{librarian} turns the card over. There is small print, and it goes on for some while.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"cast": {"librarian": "-2"}},
        },
    ],
}
