# The Embalming Spa
# A new spa for the recently deceased. You've been feeling a bit loose.

EVENT = {
    "id": "zombie_spa_day",
    "forms": ["zombie"],
    "title": "The Embalming Spa",
    "description": (
        "A leaflet comes through your door: 'FEELING A BIT DEAD? Pamper "
        "your remains at the Restful Rest Spa. Embalming, re-stuffing, "
        "full-body stitch check.'\n\n"
        "There's a picture of a smiling skeleton in a dressing gown. It "
        "looks very relaxed."
    ),
    "options": [
        {
            "label": "Book the full treatment",
            "description": "Embalming, polishing, the lot.",
            "critical_success": "You come out pickled to perfection. You won't fall apart for months, and you smell faintly of lavender.",
            "success": "A lovely day of being embalmed. You feel firmer, tighter and almost alive.",
            "mild_success": "You feel better, but they used too much formaldehyde. You smell like a science lab.",
            "mild_failure": "The spa is understaffed and you're left in the steam room all day. You're a bit soggy now.",
            "failure": "They mix you up with the client next door. You leave with someone else's knee.",
            "critical_failure": "The embalming fluid is past its sell-by date. You go green, then purple, then a colour with no name.",
            "checks": {"health": 1},
            "effects": {"money": "-M", "health": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Just have the stitch check",
            "description": "The budget option. A quick once-over.",
            "critical_success": "The stitcher finds a loose bit you didn't know about and fixes it with a lovely blanket stitch. Free of charge.",
            "success": "Everything is tightened up. You feel neat and tidy.",
            "mild_success": "Most of you is stitched, but they ran out of thread before your left foot.",
            "mild_failure": "They stitch your sleeve to your side. You walk out with one arm stuck in a permanent wave.",
            "failure": "They pull one thread too hard and you unravel a bit on the table.",
            "critical_failure": "They pull the wrong thread and your whole arm comes off in their hand. They give it back in a bag.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "zombie_spare_arm",
                                "option": "give_it_back_washed_and_ironed",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "They check your stitches and ask whether anything else is still on loan from the Sunday ramble. Nothing is. A relief to all.",
                    "failure": "They find one stitch from a borrowed arm, pull it, and you unravel a bit on the table.",
                }
            ],
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "-XS", "health": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Do it yourself in the bath",
            "description": "A bath of vinegar can't be that different.",
            "critical_success": "You pickle yourself beautifully. You're firm, fresh and tangy. Your neighbours say you look years younger.",
            "success": "A long soak in vinegar. You feel firmer and slightly tangy.",
            "mild_success": "It works, sort of. You smell of chip shops wherever you go.",
            "mild_failure": "You fall asleep in the bath and wake up a bit too pickled. Your fingers are like gherkins.",
            "failure": "The vinegar makes your skin peel. All of it. You're mostly bone for a while.",
            "critical_failure": "You fall asleep in a hot bath and dissolve entirely. Someone pulls the plug before anyone thinks of the sieve.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Dissolved in the bath",
        },
        {
            "label": "Embrace the rot",
            "description": "Bits fall off. That's life. Well, death.",
            "critical_success": "You make peace with your rotting body. People find your calm inspiring and you start a meditation group.",
            "success": "You accept yourself as you are. It's freeing. You lose a toe and don't even mind.",
            "mild_success": "You feel at peace, mostly. Flies follow you everywhere, but they're quite polite.",
            "mild_failure": "Your nose falls off on the bus. A child picks it up and keeps it.",
            "failure": "Several bits fall off on the way to the shops. You leave a little trail.",
            "critical_failure": "You leave an arm, both ears and a kneecap on the high street. The council sends a man with a bucket.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -20, "social": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "critical_failure_effects": {"social": -40, "happiness": -25},
        },
    ],
}
