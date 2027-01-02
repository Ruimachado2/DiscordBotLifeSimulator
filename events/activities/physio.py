# Seeing to an injury (an activity: players pick it with /activity).
# Only offered while the character has an injury; success heals one
# ("-inj_any", engine/injuries.py).

EVENT = {
    "id": "activity_physio",
    # An activity: never the day's event, its options are picked with /activity.
    "activity": True,
    "conditions": {"injuries": {"min": 1}},
    "title": "Fixing What's Broken",
    "description": "Something still hurts from last time. It's time somebody had a proper look at it.",
    "options": [
        {
            "label": "Book a physio",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["mut_rubber_bones"],
                    },
                    "success": "The physio bends the sore bit the wrong way by accident. With bones like yours it doesn't hurt at all, and it springs back as good as new.",
                    "failure": "The physio spends the session folding you into shapes, fascinated. It's comfortable, and it fixes nothing.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_lifter_passing_the_elbow",
                                "outcome": "big_win",
                                "option": "ask_for_her_recovery_tips",
                            },
                        ],
                    },
                    "success": "The physio reads your stretches, asks who taught you and says they're better than the textbook. Six sessions and it's fixed.",
                },
            ],
            "description": "A strict person with strong thumbs. Heals an injury if it goes well.",
            "critical_success": "The physio finds the exact spot, presses it once and something clicks back where it belongs. You walk out feeling ten years younger.",
            "success": "Six sessions of stretches and strict looks, and it's fixed. You even do the exercises at home.",
            "mild_success": "It takes longer than promised and the exercises are boring, but it heals in the end.",
            "mild_failure": "You stop doing the exercises after day two. The physio can tell. It still hurts.",
            "failure": "The physio says it'll take months. You've paid for the first week and it's no better.",
            "critical_failure": "The physio's thumbs find a brand-new sore bit you didn't know you had. The old one still hurts too.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"money": "-M", "stress": "+XS"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["-inj_any"]},
        },
        {
            "label": "Gentle swimming every morning",
            "description": "Slow lengths with the over-eighties. Free, but slow to work.",
            "critical_success": "The water does wonders. Within a fortnight the injury has gone, and the over-eighties have made you an honorary member.",
            "success": "Length after slow length, it eases off and then it's gone.",
            "mild_success": "It takes weeks of lengths, but one morning you realise it doesn't hurt any more.",
            "mild_failure": "The pool is closed for a week because of 'an incident'. You never find out what.",
            "failure": "You swim every day and it doesn't help at all, but you're very good at backstroke now.",
            "critical_failure": "An over-eighty in a flowery cap swims straight into you. Now two things hurt.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+S", "stress": "-XS"},
            "sets": {"flags": ["-inj_any"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["mut_gills"]},
                    "success": "You do your lengths along the bottom, where it's quiet, length after slow length, and one morning it has simply gone.",
                    "failure": "Six mornings lying on the bottom of the pool breathing comfortably is very relaxing and fixes nothing.",
                },
            ],
        },
        {
            "label": "Try the miracle cream from the market",
            "description": "It smells of mint and bad decisions.",
            "critical_success": "Against all science, the cream works. The injury is gone overnight. The market stall has vanished when you go back for more.",
            "success": "You rub it in every night and, somehow, it gets better. You'll never know if it was the cream.",
            "mild_success": "It tingles, it stinks, and slowly it heals. You smell of mint for a month.",
            "mild_failure": "The cream does nothing except turn your skin a gentle green.",
            "failure": "The cream gives you a rash. Now the injury has company.",
            "critical_failure": "The cream was furniture polish. You are very shiny and still hurt.",
            "checks": {"happiness": 1},
            "effects": {"money": "-XS"},
            "failure_effects": {"happiness": "-XS"},
            "sets": {"flags": ["-inj_any"]},
        },
    ],
}
