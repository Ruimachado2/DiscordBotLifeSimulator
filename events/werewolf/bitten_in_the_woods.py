# Something in the Woods

EVENT = {
    "id": "wolf_bitten",
    "conditions": {"form": "human"},
    "weight": 0.12,
    "once": True,
    "title": "Something in the Woods",
    "description": (
        "You're camping. It's a full moon. Something very large and very "
        "hairy is rummaging through your cool box, eating your sausages.\n\n"
        "It looks up at you. Its eyes glow. It has mustard on its chin."
    ),
    "options": [
        {
            "label": "Offer it the rest of the sausages",
            "description": "Peace through processed meat.",
            "success": "It takes the sausages, nods politely and lopes off into the night. You keep your sleeping bag and your humanity.",
            "failure": "It takes the sausages and, as a thank-you, gives you a friendly little nip. You feel strangely hairy by morning.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_sets": {"form": "werewolf"}
        },
        {
            "label": "Fight it off",
            "description": "With a tent pole.",
            "success": "You poke it on the nose. It yelps, looks deeply offended and leaves. You are the bravest camper alive.",
            "failure": "The tent pole snaps. The creature bites you, apologises (somehow) and runs away. Your eyebrows are growing fast.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": "-M"},
            "failure_sets": {"form": "werewolf"}
        },
        {
            "label": "Ask to join the pack",
            "description": "It looks like it's having a great time.",
            "success": "It considers you, then gently bites your arm. You wake up at sunrise, naked in a field, feeling incredible. You're a werewolf now.",
            "failure": "It laughs at you. A werewolf laughing is a terrible sound. You go home, unbitten and a little hurt.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"form": "werewolf"}
        },
        {
            "label": "Zip up the tent and hide",
            "description": "It can't get you if you can't see it.",
            "success": "You hear munching, a burp and footsteps fading away. In the morning, your cool box has been neatly washed up.",
            "failure": "It decides your tent looks cosy and climbs in. You spend the night spooning a werewolf. It doesn't bite. Probably.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"}
        }
    ]
}
