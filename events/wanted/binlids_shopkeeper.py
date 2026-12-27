# The street remembers: bin lids against the shopkeeper.

EVENT = {
    "id": "ambush_shopkeeper_binlids",
    "title": "Bin Lids Against the Shopkeeper",
    "description": "You're cornered by the shopkeeper. Then you hear it, all down the road: the clang of bin lids. The street hasn't forgotten who won them the war.",
    "ambush": "shopkeeper",
    "no_tokens": True,
    "weight": 3,
    "conditions": {
        "flags": ["war_street_won"],
    },
    "options": [
        {
            "label": "Lead the charge",
            "description": "Once more, for the street.",
            "critical_failure": "You drop your lid on your own foot and the charge goes the wrong way.",
            "failure": "Half the street thought it was bin day.",
            "mild_failure": "A lot of clanging and not much moving.",
            "mild_success": "They back off.",
            "success": "A glorious rout. Nobody will be back.",
            "critical_success": "Songs are written. Your pursuers send a written surrender.",
            "checks": {
                "health": 1,
            },
            "sets": {
                "flags": ["-wanted_shopkeeper"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Let the neighbours handle it",
            "description": "You've done your bit.",
            "critical_failure": "They handle it by handing you over.",
            "failure": "They get distracted by gossip.",
            "mild_failure": "A long stand-off over a hedge.",
            "mild_success": "A stern word does it.",
            "success": "They see them off without spilling their tea.",
            "critical_success": "They form a permanent watch in your honour.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-wanted_shopkeeper"],
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
