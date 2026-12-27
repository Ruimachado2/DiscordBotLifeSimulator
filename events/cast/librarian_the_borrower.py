# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_librarian_favour [cast/librarian_favour.py]: go_and_ask_politely on a win (in 4 to 12 days)
# --- End of story links ---

# The borrower from 1994, freed of one book, has another problem.

EVENT = {
    "id": "cast_librarian_the_borrower",
    "title": "The Borrower Would Like to Come Back",
    "conditions": {
        "cast": {
            "librarian": "met",
        },
        "flags": [
            "-wanted_librarians",
        ],
        "not_happened": [
            {
                "event": "ambush_librarians",
                "option": "turn_the_head_librarian_into_a_frog",
                "outcome": "win",
            },
        ],
    },
    "after": {
        "event": "cast_librarian_favour",
        "option": "go_and_ask_politely",
        "outcome": "win",
        "in_days": [
            4,
            12,
        ],
    },
    "once": True,
    "description": "The borrower you visited for {librarian} is on your step, clutching a library card that expired in 1994. 'You were so nice about it,' they say. 'I haven't dared go back in. Would you come with me?'",
    "options": [
        {
            "label": "Walk them to the desk",
            "description": "Hold their hand if you must.",
            "critical_success": "{librarian} stares, then stamps a new card without a word about the fine. The borrower sobs. So, very quietly, does she.",
            "success": "It goes well. They leave with three books and a date to bring them back.",
            "mild_success": "They get as far as the returns slot and call it progress.",
            "mild_failure": "They bolt at the automatic doors, twice.",
            "failure": "{librarian} produces the file. It is very thick. The borrower goes home.",
            "critical_failure": "Somehow the old fine ends up on your card, and you pay it to stop the crying.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "librarian": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "librarian": "-1",
                },
            },
        },
        {
            "label": "Return something for them",
            "description": "A practice run.",
            "critical_success": "Behind the dust jacket is an old savings note. {librarian} says unclaimed things belong to whoever was kind.",
            "success": "You hand it over with a smile and the borrower is free.",
            "mild_success": "It goes in the slot, mostly.",
            "mild_failure": "You post it in the wrong slot, which is for keys.",
            "failure": "{librarian} finds a biscuit used as a bookmark and believes it was you.",
            "critical_failure": "The book falls apart at the desk. There is a silence you could shelve.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "cast": {
                    "librarian": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "librarian": "-1",
                },
            },
        },
        {
            "label": "Put the kettle on instead",
            "description": "One brave thing at a time.",
            "critical_success": "Three cups in, they're ready. They go alone, and {librarian} sends you a laminated card that just says 'THANK YOU'.",
            "success": "A nice cup of tea and no pressure. They say they'll try next week.",
            "mild_success": "They drink it and talk about 1994.",
            "mild_failure": "They talk about 1994 until you're both asleep.",
            "failure": "They leave a ring on your own library book.",
            "critical_failure": "{librarian} hears you're harbouring them and draws the obvious conclusion.",
            "effects": {
                "stress": "-S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "cast": {
                    "librarian": "-1",
                },
            },
        },
    ],
}
