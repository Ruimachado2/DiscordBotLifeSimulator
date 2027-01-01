# Ribbon at the Museum

EVENT = {
    "id": "mus_grand_reopening",
    "stages": [
        "teen",
        "adult",
        "senior",
    ],
    "title": "Ribbon at the Museum",
    "description": "The new Toilet Wing is opening, and Mayor {mayor} has a cold. Somebody has to cut the ribbon, and {neighbour} has arrived early with scissors of their own.",
    "conditions": {
        "cast": {
            "neighbour": "met",
        },
    },
    "options": [
        {
            "label": "Cut the ribbon yourself",
            "description": "Snatch the glory.",
            "critical_success": "One clean snip, a perfect speech, and your photo hangs above the hand dryer for ever.",
            "success": "You cut it to warm applause. {neighbour} claps, eventually.",
            "mild_success": "It takes five goes with blunt scissors, but it's cut.",
            "mild_failure": "{neighbour} cuts it half a second before you.",
            "failure": "You cut the ribbon and Mayor {mayor}'s scarf.",
            "critical_failure": "You cut the ribbon holding up the curtain holding up the pole. Down they all come.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "standing": {"failure": {"council": "-1"}},
            "sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_donate_junk",
                                "option": "donate_the_spoon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You cut it to warm applause, as a known benefactor of spoons. {neighbour} claps, eventually.",
                    "mild_failure": "{neighbour} cuts it half a second before you, saying you've already had a spoon.",
                }
            ],
        },
        {
            "label": "Let your neighbour do it",
            "description": "They came equipped.",
            "critical_success": "{neighbour} is so touched that they give a speech about you instead.",
            "success": "{neighbour} beams and shares the celebratory sausage rolls.",
            "mild_success": "{neighbour} enjoys it and takes all the credit for the wing.",
            "mild_failure": "{neighbour} talks for fifty minutes while everyone needs the new facilities.",
            "failure": "{neighbour} drops the scissors on your foot.",
            "critical_failure": "{neighbour} announces that the whole thing was your idea, just as the plumbing fails.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
                "social": "+S",
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                },
            },
        },
        {
            "label": "Test the new wing",
            "description": "Somebody has to go first.",
            "critical_success": "You're the first ever visitor, and there's a certificate and a golden loo roll for it.",
            "success": "Spotless. You report back to cheers.",
            "mild_success": "Fine, though the hand dryer has opinions.",
            "mild_failure": "The lock sticks during the speeches.",
            "failure": "The tap bursts over your front.",
            "critical_failure": "You lean on the wall to show how solid it is. It lies down, with you under it, in front of Mayor {mayor}. The brass band plays on for a bit.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "health": "+S",
            },
            "failure_sets": {
                "flags": [
                    "mood_humiliated",
                ],
            },
            "deadly": "Squashed under the grand reopening of the new wing",
        },
    ],
}
