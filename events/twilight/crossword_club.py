# The Crossword Club

EVENT = {
    "id": "twilight_crossword_club",
    "stages": ["senior"],
    "title": "Seven Across",
    "description": (
        "The Thursday crossword club at the library has been stuck on the same clue for three weeks: 'A thing you can hear but not see (7)'. Fourteen retired minds are in despair. A retired headmaster has started muttering.\n\n"
        "Everyone looks at you."
    ),
    "options": [
        {
            "label": "Say the first word that comes to mind",
            "description": "Trust your first idea.",
            "critical_success": "The word is 'silence'. It fits, it is correct, and the room erupts. You are given the last biscuit.",
            "success": "You say a word that fits. The club cheers and a small prize is ordered.",
            "mild_success": "It fits, but only if you don't look too closely. The headmaster accepts it.",
            "mild_failure": "It is one letter short. The club sighs.",
            "failure": "You say a word that is not even a word. A retired doctor gives you a look.",
            "critical_failure": "You say a rude word by mistake. The librarian shushes you for ten minutes.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "You murmur something about your degree and say a word that fits. The club cheers and a small prize is ordered.",
                    "mild_failure": "'I have a degree,' you say, and then a word that nearly fits. The headmaster writes it in pencil.",
                    "failure": "You explain, as a graduate, why your word is correct. It is not a word. A retired doctor gives you a look.",
                    "critical_success": "The word, its Latin root and a footnote. The retired headmaster asks to see your certificate, then asks you to take over the club.",
                },
            ],
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Suggest a break and a cup of tea",
            "description": "No clue is solved on an empty stomach.",
            "critical_success": "Over tea, someone mentions a clue about the vicar and the answer comes to all of you at once. You are a hero, with a chocolate biscuit.",
            "success": "The tea helps, and so does the biscuit. Spirits are lifted.",
            "mild_success": "It is a pleasant break, even if no answer arrives.",
            "mild_failure": "The tea urn is broken. You drink warm squash.",
            "failure": "You come back to find the headmaster has filled in the wrong word in pen.",
            "critical_failure": "The headmaster has filled in the whole puzzle with nonsense. He is very proud.",
            "text_variants": [
                {
                    "conditions": {"flags": ["bucket_summit"]},
                    "success": "Over tea you tell them about the view from the top of the big hill. Spirits are lifted, and one clue falls.",
                    "critical_success": "Halfway through your hill story the headmaster leaps up: the answer was 'an echo'. He hugs you.",
                    "failure": "You tell the hill story again. You come back to find the headmaster has filled in the wrong word in pen to escape it.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S", "social": "+XS"},
        },
        {
            "label": "Admit you have no idea",
            "conduct": "honest",
            "description": "Honesty is the best policy.",
            "critical_success": "Everyone is so relieved that they admit they have no idea either. The club becomes closer through all not knowing.",
            "success": "The club laughs and moves on to the next clue. You feel lighter.",
            "mild_success": "A pause, a shrug, a few kind nods. Fine.",
            "mild_failure": "The headmaster sighs. You feel you have let him down.",
            "failure": "The headmaster says he expected better from you. He is nearly crying.",
            "critical_failure": "You are told to leave the club until you learn to spell.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"social": "-XS"},
        },
        {
            "label": "Take it home and sleep on it",
            "description": "The answer will come in the night.",
            "critical_success": "You wake at three in the morning with the answer. You tell nobody and feel smug until Thursday.",
            "success": "The answer arrives with the tea in the morning. A small triumph.",
            "mild_success": "You wake up with half an idea and a stiff neck.",
            "mild_failure": "You dream about crosswords all night and wake up exhausted.",
            "failure": "You sleep badly and wake up with a clue in your head that is wrong.",
            "critical_failure": "You wake up with the wrong answer and tell the whole club. It is very wrong.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "twilight_grandchild_gadget"}]},
                    "success": "At breakfast the smart speaker says the answer, unprompted. You take full credit at the library.",
                    "failure": "The smart speaker didn't quite catch the clue, and tells you about sheep all night.",
                }
            ],
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
