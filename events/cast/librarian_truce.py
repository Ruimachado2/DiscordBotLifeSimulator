# The Head Librarian introduces herself by proposing a truce over tea.

# She can't turn up if the character has already turned her into a frog.
NOT_A_FROG = [
    {
        "event": "ambush_librarians",
        "option": "turn_the_head_librarian_into_a_frog",
        "outcome": "win",
    }
]

EVENT = {
    "id": "cast_librarian_truce",
    "title": "A Truce, in Advance",
    "conditions": {
        "cast": {"librarian": "unmet"},
        "flags": ["-wanted_librarians"],
        "not_happened": NOT_A_FROG,
    },
    "description": "A woman in very soft shoes is beside you. Nobody heard her arrive. Her badge says '{librarian}, Head Librarian'.\n\nShe hands you a laminated card: 'TEA. A TRUCE.' 'It's best,' she whispers, 'to have one before anything happens.'",
    "options": [
        {
            "label": "Take tea with her",
            "description": "Quietly. No slurping.",
            "critical_success": "You sit together in perfect, friendly silence for an hour. {librarian} says it's the best conversation she has had since 1994.",
            "success": "The tea is good and the silence is better. {librarian} writes your name down in pencil, which is an honour.",
            "mild_success": "You only rattle your cup twice. {librarian} lets the second one go.",
            "mild_failure": "You dunk a biscuit and lose half of it. {librarian} watches it sink without comment.",
            "failure": "You talk the whole way through. {librarian} covers the teapot and ends the afternoon.",
            "critical_failure": "You spill your tea on a returned book. {librarian} is silent for so long that you start to apologise to the walls.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "ambush_librarians"}]},
                    "success": "The tea is good. Neither of you mentions the ambush. {librarian} writes your name down in pencil, so that it can be rubbed out.",
                },
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"librarian": "+2"}},
            "failure_sets": {"cast": {"librarian": "-1"}},
        },
        {
            "label": "Ask about the moss book",
            "description": "Everyone wants to know.",
            "critical_success": "{librarian} studies you for a long moment, then lets you see the spine. You are one of very few.",
            "success": "{librarian} doesn't answer, but she seems pleased you asked nicely, and lends you something with pictures.",
            "mild_success": "{librarian} changes the subject to bookmarks, at length. You learn a fair amount about bookmarks.",
            "mild_failure": "{librarian} raises one finger to her lips and leaves it there.",
            "failure": "{librarian} takes the biscuits back.",
            "critical_failure": "{librarian} produces a second card with your name on it and begins, slowly, to laminate it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"librarian": "+1"}},
            "failure_sets": {"cast": {"librarian": "-2"}},
        },
        {
            "label": "Offer to volunteer instead",
            "description": "A truce with shelving in it.",
            "critical_success": "You shelve an entire trolley without a single squeak. {librarian} gives you your own date stamp to hold, briefly.",
            "success": "You're a natural with the returned books. {librarian} nods, which for her is huge praise.",
            "mild_success": "You file most things in roughly the right place. She follows behind, silently.",
            "mild_failure": "The trolley has a squeaky wheel. It is somehow your fault.",
            "failure": "You shelve the atlases under gardening. {librarian} closes her eyes.",
            "critical_failure": "You topple a whole bay. The noise is remembered by everyone present.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"librarian": "+2"}},
            "failure_sets": {"cast": {"librarian": "-1"}},
        },
        {
            "label": "Say you're not much of a reader",
            "conduct": "honest",
            "description": "Honesty is a policy.",
            "critical_success": "{librarian} takes it as a challenge, finds the one book you'd love and is right. You read it twice.",
            "success": "{librarian} nods kindly and leaves you a leaflet about audiobooks.",
            "mild_success": "{librarian} says everyone is a reader eventually. It sounds only slightly like a threat.",
            "mild_failure": "{librarian} looks at you as one looks at a torn page.",
            "failure": "You say it too loudly. Several people turn round, all in soft shoes.",
            "critical_failure": "{librarian} whispers 'we'll see' and enrols you on a list you can't find the end of.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"librarian": "+1"}},
            "failure_sets": {"cast": {"librarian": "-1"}},
        },
    ],
}
