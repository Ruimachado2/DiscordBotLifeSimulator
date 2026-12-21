# Can start a spreading snail infestation (data/disasters.py).

EVENT = {
    "id": "disaster_start_one_snail",
    "title": "Just One Snail",
    "description": (
        "There's a snail on your kitchen window. Inside. It's quite a nice snail, "
        "with a stripy shell. It's looking at you.\n\n"
        "You can't help noticing a faint silvery trail leading back to a crack in the "
        "skirting board. Quite a lot of silvery trails, actually."
    ),
    "options": [
        {
            "label": "Pop it outside and seal the crack",
            "description": "Polite eviction, and a bit of filler.",
            "critical_success": "Snail out, crack sealed, and you find a family of hedgehogs in the garden who'll eat any others. Sorted.",
            "success": "The snail goes back to the garden and the crack is filled. No more snails.",
            "mild_success": "You seal the crack, though the filler is lumpy. It holds.",
            "mild_failure": "You seal the wrong crack. The next morning there are forty snails on the window.",
            "failure": "You open the crack wider trying to seal it. Snails pour out like a slow, wet waterfall.",
            "critical_failure": "Behind the skirting board is a snail city. You've just knocked on its front door.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "failure_sets": {"flags": ["disaster_snails"]},
        },
        {
            "label": "Adopt the snail",
            "description": "His name is Gordon now.",
            "critical_success": "Gordon is a delight. He lives in a jar with a leaf and you love him. No other snails come. He's an only snail.",
            "success": "Gordon settles into a jar on the windowsill. He seems happy. You're happy, and he's yours now.",
            "mild_success": "Gordon lives in a jar. He keeps escaping, but he always comes back.",
            "mild_failure": "Gordon has friends. Gordon invites his friends. The infestation begins.",
            "failure": "Gordon was not a he. Gordon has had babies. Hundreds of them.",
            "critical_failure": "Gordon was the scout. The army arrives at dawn.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"flags": ["disaster_snails"]},
            "sets": {"pets": "+1"},
        },
        {
            "label": "Ignore it",
            "description": "One snail never hurt anyone.",
            "critical_success": "The snail leaves by itself, and takes its trails with it. Mystery solved.",
            "success": "The snail wanders off. You don't see another one.",
            "mild_success": "You see one or two more, but they leave on their own.",
            "mild_failure": "One snail becomes ten. Ten becomes a hundred. Ignoring it didn't work.",
            "failure": "The next morning there are snails in your shoes. All your shoes.",
            "critical_failure": "The snails are everywhere, and one of them is wearing the stripy shell like a crown.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "failure_sets": {"flags": ["disaster_snails"]},
        },
    ],
}
