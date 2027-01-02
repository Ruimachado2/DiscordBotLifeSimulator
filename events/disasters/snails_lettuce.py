# Snails meet photosynthesis: they think the character is food.

EVENT = {
    "id": "disaster_snails_lettuce",
    "title": "You Look Delicious",
    "description": "You dozed off in a patch of sun by the window, turning gently green. You've woken up with the snails queueing politely up your leg. They seem to have mistaken you for a lettuce.",
    "weight": 3,
    "conditions": {
        "flags": ["disaster_snails", "mut_photosynthesis"],
    },
    "no_tokens": True,
    "options": [
        {
            "label": "Lead them out to the garden",
            "description": "Where the salad goes, they'll follow.",
            "critical_failure": "You trip on the step and the whole queue climbs aboard. You're wearing them now, and more are on the way.",
            "failure": "They follow you out, then straight back in, with friends.",
            "mild_failure": "You lead them to the door, where they stop to think. More arrive while they do.",
            "mild_success": "You shuffle down the path and they follow, one nibble at a time. They're gone.",
            "success": "Like the leader of a leafy parade, you walk the lot to the allotment and slip home without them. They're gone.",
            "critical_success": "You lead them to a field of cabbages. They're so grateful that they never look at your house again.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-disaster_snails"],
            },
            "failure_sets": {
                "flags": ["spread_snails"],
            },
        },
        {
            "label": "Explain that you are not a lettuce",
            "description": "Calmly. With diagrams.",
            "critical_failure": "They ask for proof. You can't stop photosynthesising while you give it. The house fills up.",
            "failure": "The front snail takes a thoughtful bite to check. The others are keen to check too.",
            "mild_failure": "They hear you out but still don't believe you. More come to hear the argument.",
            "mild_success": "They accept that you're mostly not a lettuce, and leave disappointed. They're gone.",
            "success": "They apologise for the mix-up and file out. They're gone.",
            "critical_success": "They're so embarrassed that they leave at once, and somebody pushes a tiny written apology under the door.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-disaster_snails"],
            },
            "failure_sets": {
                "flags": ["spread_snails"],
            },
        },
        {
            "label": "Draw the curtains and stop being green",
            "description": "No sun, no salad.",
            "critical_failure": "In the dark they can't see you either, and settle in for good all over the house.",
            "failure": "You go pale and miserable. The snails wait. They're good at it.",
            "mild_failure": "A gap in the curtains gives you away. More turn up.",
            "mild_success": "After a long dull day you fade to beige and they lose interest. They're gone.",
            "success": "You sit in the dark until they decide you've gone bad, and leave. They're gone.",
            "critical_success": "You have the best nap of your life, and wake to a clean house and no snails.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "sets": {
                "flags": ["-disaster_snails"],
            },
            "failure_sets": {
                "flags": ["spread_snails"],
            },
            "critical_failure_effects": {"happiness": -30},
        },
    ],
}
