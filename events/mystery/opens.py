# The town mystery, part one: the police are puzzled. Booked by
# engine/mystery.py, which also picks the case and who did it. The case goes
# on whatever is picked here.

EVENT = {
    "id": "mystery_opens",
    "title": "{case}",
    "description": (
        "{case_story}.\n\n"
        "Inspector Dimmock of the local police has put tape round everything, including "
        "himself. 'I'll be honest,' he says, showing you an empty notebook. 'We're puzzled.' "
        "He looks at you the way people look at a spare chair.\n\n"
        "There are six suspects, one of them did it, and somebody has to work out who."
    ),
    "followup_only": True,
    "once": True,
    "sets": {"flags": ["mystery_open"]},
    "options": [
        {
            "label": "Offer to help the inspector",
            "description": "He has a police badge. You have ideas.",
            "critical_success": "He shakes your hand for a full minute, gives you a staff badge and hands over the one thing he had found and hadn't understood.",
            "success": "He makes you a helper for a while. You get a badge. Your name is nearly right on it.",
            "mild_success": "He says you can come along if you bring your own biscuits.",
            "mild_failure": "He says he'll ring you. He writes your number on his hand, and then washes it.",
            "failure": "He asks where you were when it happened, and it takes you an hour to show that you are not a seventh suspect.",
            "critical_failure": "He arrests you, then the tape, then himself. It's sorted out by supper, but you're in a mood about it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+XS"},
            "critical_success_sets": {"flags": ["clue_any"]},
        },
        {
            "label": "Buy a magnifying glass",
            "description": "Start your own investigation. Properly.",
            "critical_success": "You're so good with it that you spot something on your way out of the shop.",
            "success": "You spend the evening practising on the carpet. The carpet did nothing, but you're ready.",
            "mild_success": "It's a bit scratched, so everything looks guilty.",
            "mild_failure": "You study the scene through the wrong side. Everything is very small and far away.",
            "failure": "You set fire to a hedge by looking at it too closely in the sun.",
            "critical_failure": "You set fire to the inspector's notebook. It was empty, he admits, but it was his.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "-XS"},
            "critical_success_sets": {"flags": ["clue_any"]},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Ask the geese what they saw",
            "description": "They see everything. They'll want something for it.",
            "critical_success": "The oldest one listens, thinks, and walks you to the exact spot. The others stand guard while you look.",
            "success": "They've seen it all, and they show you a part of it, for a fair price in crusts.",
            "mild_success": "One goose nods at the ground, once. It's all you'll get, but it's enough.",
            "mild_failure": "They take the crusts and say nothing, for a very long time.",
            "failure": "They're insulted you'd think they'd tell. They walk you home, hissing.",
            "critical_failure": "They've seen it all, and now they've seen you ask. It's noted down somewhere.",
            "difficulty": "hard",
            "checks": {"social": 1},
            "effects": {"stress": "+XS", "happiness": "+S"},
            "sets": {"flags": ["clue_any"]},
            "standing": {
                "critical_success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Say it's nothing to do with you",
            "description": "It isn't. It won't help.",
            "critical_success": "You go home and have a lovely bath. The inspector is on the doorstep when you get out, but it was a lovely bath.",
            "success": "You get a quiet evening. By morning the inspector has put you down as 'keen'.",
            "mild_success": "You get as far as your gate before he asks what you think.",
            "mild_failure": "'That's what the culprit would say,' says the inspector, and follows you home for tea.",
            "failure": "You say it so firmly that the whole street comes out to hear you say it again.",
            "critical_failure": "It's in the paper: 'NOTHING TO DO WITH ME', with your photo. Nobody has ever looked more involved.",
            "effects": {"stress": "-S"},
        },
    ],
}
