# Frogs in the Wellies

EVENT = {
    "id": "camp_frogs_in_wellies",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Frogs in the Wellies",
    "description": "Each of your wellington boots contains a frog. They've put tiny signs up. One says NO EVICTIONS.",
    "options": [
        {
            "label": "Negotiate terms",
            "description": "Sit down on the grass and talk it out.",
            "critical_success": "You broker the Treaty of the Left Boot. Frogs everywhere now raise a damp little cheer at your name.",
            "success": "They agree to leave by noon in return for a saucer of rainwater.",
            "mild_success": "One frog leaves. The other wants it in writing.",
            "mild_failure": "They add a second demand, about ponds, that you can't follow.",
            "failure": "Talks collapse. They invite friends into your sleeping bag.",
            "critical_failure": "You say 'ribbit' to break the ice. It was the worst possible thing to say.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "happiness": "+M",
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
        },
        {
            "label": "Tip them out",
            "description": "They're your boots.",
            "critical_success": "They bounce off laughing and leave behind a coin each, clearly rent.",
            "success": "Out they plop. Boots reclaimed.",
            "mild_success": "They come out, then hop straight back in while you find your socks.",
            "mild_failure": "You tip too hard and throw a boot into the hedge.",
            "failure": "You put your foot in before checking. There was a third.",
            "critical_failure": "The frogs organise. By evening there's a picket round your tent and you can't get out.",
            "difficulty": "easy",
            "effects": {
                "fitness": "+XS",
            },
            "sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-2",
                },
            },
            "money_gained": {
                "critical_success": "+XS",
            },
        },
        {
            "label": "Wear sandals",
            "description": "Let them have the boots.",
            "critical_success": "The frogs are so grateful that they keep the whole campsite's slugs off your things for a week.",
            "success": "Your feet are breezy and the frogs are happy. Everyone wins.",
            "mild_success": "Fine until the nettles.",
            "mild_failure": "It rains. Of course it rains.",
            "failure": "You step in something in the dark that defies description.",
            "critical_failure": "You stub every toe on every peg, in order.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
        },
    ],
}
