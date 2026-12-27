# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   faction_castle_thank_you [factions/castle_thank_you.py]: help_him_find_his_stop on a win (in 4 to 12 days)
# --- End of story links ---

# How a human gets to know the vampires.

EVENT = {
    "id": "faction_vampire_night_bus",
    "title": "The Night Bus",
    "description": (
        "On the last bus home, a pale man in a velvet cape sits down next to you. "
        "He smells of old churches and expensive cologne. He's clearly lost.\n\n"
        "'Excuse me,' he says, 'is this the stop for the castle? I have not taken "
        "a bus since 1743.'"
    ),
    "faction": "vampires",
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Help him find his stop",
            "conduct": "kind",
            "description": "Everyone gets lost sometimes.",
            "critical_success": "You get him home just before sunrise. He's so grateful he gives you a ring that 'will open certain doors, at night'. Word spreads among his kind.",
            "success": "You walk him to his castle. He bows deeply and says the vampires will remember your kindness.",
            "mild_success": "You get him to the right street. He thanks you with a very old coin you can't spend.",
            "mild_failure": "You send him the wrong way. He's very polite about it, but he will remember.",
            "failure": "You take him to a 24-hour garlic bread shop by mistake. He hisses at you as he leaves.",
            "critical_failure": "You open the curtains on the bus 'to help him see'. It's dawn. He is extremely cross, and also slightly on fire.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "rep": {
                            "vampires": {
                                "max": -3,
                            },
                        },
                    },
                    "success": "He knows your name, and not in a good way. Still, you get him home, and he says he'll put in a word.",
                    "mild_success": "He recognises you, stays very upright and lets you walk him as far as the corner.",
                    "failure": "He realises who you are halfway there, and you both walk much faster, in the same direction, unfortunately.",
                },
            ],
        },
        {
            "label": "Pretend to be asleep",
            "conduct": "selfish",
            "description": "Do not make eye contact with the cape man.",
            "critical_success": "You pretend so well you really fall asleep, and wake up at your stop, rested and unbitten.",
            "success": "He gives up and asks someone else. You get home safely, with a great story.",
            "mild_success": "He sits next to you all the way, humming. Nothing happens, but it's a long journey.",
            "mild_failure": "You snore. He's offended on behalf of the whole night.",
            "failure": "He knows you're pretending. 'I can hear your heart,' he says. You do not sleep that night.",
            "critical_failure": "You 'sleep' past your stop and end up at the castle. He's very surprised to see you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"vampires": "-1"}},
        },
        {
            "label": "Offer him your garlic bread",
            "description": "You were saving it, but he looks hungry.",
            "critical_success": "He is so moved by the gesture that he laughs for a whole minute. The vampires talk about 'the garlic bread human' for years, fondly.",
            "success": "He explains, very kindly, why he can't. You both laugh about it. He says you're 'delightfully ignorant'.",
            "mild_success": "He politely declines and moves seats. Fair enough.",
            "mild_failure": "He takes it as a threat. He moves to the top deck and glares down the stairs.",
            "failure": "He takes it as a VERY serious threat. You hear him on the phone to someone called 'the Elders'.",
            "critical_failure": "The garlic bread touches his hand. There's smoke, screaming and a very long complaint to the bus company.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
