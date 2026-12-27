# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_nine_hundredth_reading [alien_abduction/nine_hundredth_reading.py]: pick_the_next_book_yourself on high success (in 6 to 14 days)
# --- End of story links ---

# The Book Club Takes a Turn

EVENT = {
    "id": "alien_library_book_club",
    "stages": ["adult", "senior"],
    "weight": 0.3,
    "title": "The Book Club Takes a Turn",
    "description": (
        "Your book club is discussing a rather bleak Scandinavian novel when "
        "three new members arrive. They are tall, grey and very keen. One of "
        "them has brought snacks that are still moving.\n\n"
        '"We have read the book," says the tallest. "We read it nine hundred '
        'times. We have notes."'
    ),
    "options": [
        {
            "label": "Ask for their notes",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_nine_hundredth_reading",
                                "option": "offer_them_the_sequel",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "They've moved on to the sequels and have notes on all of them. You learn a startling amount about the vicar.",
                    "failure": "Their notes on the sequel give away the ending of tonight's book too, somehow.",
                },
            ],
            "description": "A fresh pair of tentacles.",
            "critical_success": "Their notes are astonishing. The club has never had a better evening, and the librarian cries at the point about the herring.",
            "success": "Their reading is startling and a bit alarming, but everybody learns something about the herring.",
            "mild_success": "The notes run to four hundred pages. You skim them and nod at the right moments.",
            "mild_failure": "The notes mostly say 'why' in the margins. It is hard to disagree.",
            "failure": "They have misread the entire book as a cookery manual and the evening turns into a row about stew.",
            "critical_failure": "Their notes conclude that all humans are herring. The chair has to go for a lie-down.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Try the moving snacks",
            "description": "It would be rude not to.",
            "critical_success": "They taste like Christmas, and nothing has ever tasted this good. You are asked to bring the next batch.",
            "success": "Crunchy, then fizzy, then oddly warm. Everybody has seconds.",
            "mild_success": "Not bad, once you stop thinking about the wriggle.",
            "mild_failure": "It wriggles on the way down and again, mildly, afterwards.",
            "failure": "You hiccup in a language you don't speak for the rest of the meeting.",
            "critical_failure": "The snack tries to leave and you spend the evening chasing it round the library.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Pick the next book yourself",
            "description": "Take control of the reading list.",
            "critical_success": "You choose a warm romantic comedy. Everybody, in all galaxies, agrees it is the best book they've read.",
            "success": "Your choice is a gentle mystery, and the aliens love it so much they want to read it nine hundred times.",
            "mild_success": "The group agrees to your book on the condition that you bring biscuits.",
            "mild_failure": "The aliens vote for a book on drainage. Your pick loses by one tentacle.",
            "failure": "Your suggestion is declared 'too hopeful' and replaced by a dictionary.",
            "critical_failure": "You choose a book that turns out to be about a tentacled villain. Mistakes are made. Apologies are demanded.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Quietly leave early",
            "description": "It's a school night.",
            "critical_success": "You slip out unnoticed and get a free evening. At home, the telly is better than any book.",
            "success": "You make a polite excuse about a boiler and go home to put your feet up.",
            "mild_success": "You leave early, though you feel slightly bad about the snacks.",
            "mild_failure": "Someone spots you at the door and you have to say goodbye to every single member individually.",
            "failure": "The aliens decide you were the best reader and follow you home to ask more questions.",
            "critical_failure": "They walk you to your door, take notes on your hallway and leave a review of your coat rack.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "alien_bingo_infiltration", "option": "expose_them"}]
                    },
                    "success": "The new members clock you from the bingo and suddenly find their snacks fascinating. Nobody stops you slipping home.",
                    "failure": "The new members recognise you from the bingo. They follow you home to ask how you knew they weren't from Kent.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_bingo_infiltration",
                                "option": "make_friends_with_them",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The three in matching cardigans from bingo are here. They nod, cover for you and you slip home to your feet up.",
                    "failure": "Your friends from the bingo won't hear of you walking home alone. They follow you in and ask more questions.",
                },
            ],
        },
    ],
}
