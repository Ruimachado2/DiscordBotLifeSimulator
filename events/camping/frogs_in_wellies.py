# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   camp_boot_treaty [camping/boot_treaty.py]: negotiate_terms on a win (in 6 to 15 days)
# --- End of story links ---

# Frogs in the Wellies

EVENT = {
    "id": "camp_frogs_in_wellies",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Frogs in the Wellies",
    "description": "There is a frog in each of your wellington boots. They've put up tiny signs. One says NO EVICTIONS.",
    "options": [
        {
            "label": "Negotiate terms",
            "description": "Sit down on the grass and talk it out.",
            "critical_success": "You agree the Treaty of the Left Boot. Frogs everywhere now give a damp little cheer at your name.",
            "success": "They agree to leave by noon in return for a saucer of rainwater.",
            "mild_success": "One frog leaves. The other wants it in writing.",
            "mild_failure": "They add a second demand, about ponds, that you can't follow.",
            "failure": "Talks collapse. They invite friends into your sleeping bag.",
            "critical_failure": "You say 'ribbit' to be friendly. It was the worst possible thing to say.",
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
            "text_variants": [
                {
                    "conditions": {
                        "rep": {
                            "frogs": {
                                "min": 4,
                            },
                        },
                    },
                    "success": "They recognise you, stand to attention and are out by noon, leaving a saucer of rainwater for you.",
                    "mild_success": "One leaves at once, out of respect. The other still wants it in writing.",
                },
            ],
        },
        {
            "label": "Tip them out",
            "description": "They're your boots.",
            "critical_success": "They bounce off laughing and leave behind a coin each, clearly rent.",
            "success": "Out they plop. Boots reclaimed.",
            "mild_success": "They come out, then hop straight back in while you find your socks.",
            "mild_failure": "You tip too hard and throw a boot into the hedge.",
            "failure": "You put your foot in before checking. There was a third.",
            "critical_failure": "The frogs get organised. By evening they are protesting all round your tent and you can't get out.",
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
        {
            "label": "Talk to them as one of their own",
            "description": "It comes back to you.",
            "critical_success": "They're so moved to hear good Frog from such a big face that they guard your tent all week.",
            "success": "Two croaks and a blink. They move out with their signs, wishing you well.",
            "mild_success": "You manage the greeting and forget the rest.",
            "mild_failure": "You sound like a frog from a garden pond. They look down on you for it.",
            "failure": "You've said something about tadpoles that can't be unsaid.",
            "critical_failure": "You catch a fly halfway through, in front of pitch four.",
            "conditions": {
                "flags": ["was_frog"],
                "form": ["human"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "sets": {
                "rep": {
                    "frogs": "+2",
                },
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
        },
    ],
}
