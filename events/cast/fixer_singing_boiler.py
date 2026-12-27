# The boiler breaks, Big Sue mends it, and now it has a voice.

EVENT = {
    "id": "cast_fixer_singing_boiler",
    "title": "The Boiler Has a Voice",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 2,
    "conditions": {"cast": {"fixer": "met"}, "living": ["shared", "own_place"]},
    "description": "No hot water. {fixer} arrives, thumps the boiler twice and it roars into life, singing light opera in a deep bass.\n\n'Heat's back,' she says, packing up. 'The other business is extra. Or free. Depends if you like it.'",
    "options": [
        {
            "label": "Keep the singing",
            "description": "Culture, on tap.",
            "critical_success": "The boiler's Sunday concerts sell out. The hot water is glorious and there's a jar of takings by the door.",
            "success": "Every bath now comes with a serenade. You have never been so relaxed.",
            "mild_success": "It's lovely until it gets to the high notes, when the water runs tepid.",
            "mild_failure": "It only knows the one song.",
            "failure": "It practises scales at four in the morning.",
            "critical_failure": "It hits a note that bursts a pipe. The water is everywhere and the boiler wants applause.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "sets": {"cast": {"fixer": "+1"}},
        },
        {
            "label": "Ask her to put it back to normal",
            "description": "Just hot water, please.",
            "critical_success": "{fixer} says nobody's ever asked so nicely, and leaves the boiler silent, perfect and cheaper to run for good.",
            "success": "One more thump and it's an ordinary boiler. Bliss.",
            "mild_success": "It stops singing, but hums when it thinks you're out.",
            "mild_failure": "She can't. 'Once they've found it, they've found it.'",
            "failure": "She thumps it again and it adds a kazoo. You pay for the call-out.",
            "critical_failure": "The boiler hears you and goes on strike. {fixer} charges you for the hurt feelings.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "sets": {"cast": {"fixer": "-1"}},
            "failure_sets": {"cast": {"fixer": "-1"}},
        },
        {
            "label": "Sing a duet with it",
            "description": "You've been practising in the shower for years.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_fixer_dripping_tap",
                                "outcome": "win",
                                "option": "hold_the_torch_and_learn",
                            },
                        ],
                    },
                    "success": "You give the pipes the Secret Third Turn to tune it, then sing. {fixer} beats time with a wrench, proud as anything.",
                    "failure": "You try to tune it with the wrong spanner. You know which one. She told you nine times.",
                },
            ],
            "critical_success": "You and the boiler bring the whole street to tears. {fixer} sobs into her tool bag and calls it her finest work.",
            "success": "A splendid duet. {fixer} beats time with a wrench.",
            "mild_success": "You manage one verse before it drowns you out.",
            "mild_failure": "You come in a bar early. The boiler goes cold on you.",
            "failure": "A neighbour bangs on the wall. The boiler bangs back and you get the blame.",
            "critical_failure": "You reach for the top note and lose your voice, your dignity and the hot water.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"fixer": "+2"}},
        },
        {
            "label": "Have cold showers",
            "description": "Switch the whole thing off.",
            "critical_success": "You emerge from the cold water glowing like a Viking. You may never go back.",
            "success": "Brisk, cheap and very quiet.",
            "mild_success": "You shriek, but you're certainly awake.",
            "mild_failure": "You start washing one limb at a time.",
            "failure": "You catch a chill and the boiler hums smugly through the wall.",
            "critical_failure": "You freeze, slip and lie on the mat listening to it sing about you.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "fitness": "+XS"},
            "failure_effects": {"health": "-S"},
            "failure_sets": {"cast": {"fixer": "-1"}},
        },
        {
            "label": "Accompany it on your lute",
            "description": "It could do with a band.",
            "conditions": {
                "flags": [
                    "item_artefact_lute",
                ],
            },
            "critical_success": "The two of you are so good that people pay to sit in your hallway. {fixer} buys a season pass.",
            "success": "Lute and bass, a perfect match. The water has never been hotter.",
            "mild_success": "It's nice, though the boiler wants to lead.",
            "mild_failure": "You're in different keys all evening.",
            "failure": "A string snaps and the boiler sulks cold.",
            "critical_failure": "The harmony shakes a pipe loose, and you pay for the flood you made together.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "sets": {
                "cast": {
                    "fixer": "+2",
                },
            },
        },
    ],
}
