# The Eviction of Love
# Adults still living at home will eventually be pushed out.

EVENT = {
    "id": "home_parents_patience",
    "stages": ["young_adult", "adult"],
    "conditions": {"living": "parents"},
    "weight": 3,
    "title": "The Eviction of Love",
    "description": (
        "Your parents have hired a mariachi band to follow you around "
        "the house singing \"Time to Go\". Your mum has started "
        "introducing you to guests as \"our lodger\".\n\n"
        "This is no longer a hint."
    ),
    "options": [
        {
            "label": "Finally move out",
            "description": "Find a flatshare. It's time.",
            "success": "The band plays you out of the front door. Your parents cry with joy. Your new flatmates seem normal-ish.",
            "failure": "You move into the only room you can afford: a converted lift that still goes up and down.",
            "checks": {"social": 1, "money": 1},
            "effects": {"happiness": "+M", "social": "+M", "money": "-M"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"}
        },
        {
            "label": "Start paying them rent",
            "description": "Money talks. Mariachi walks.",
            "success": "Your parents accept. The band is dismissed, and your mum stops calling you the lodger. Mostly.",
            "failure": "Your parents take the money, then put the rent up. Then they charge for Wi-Fi.",
            "checks": {"money": 1},
            "effects": {"money": "-L", "stress": "-M", "happiness": "+XS"}
        },
        {
            "label": "Out-sing the mariachi band",
            "description": "Fight music with music.",
            "success": "Your counter-serenade is so beautiful the band joins your side. Your parents give up and join in.",
            "failure": "You lose the sing-off badly. The band writes a new song about it. It's a hit.",
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "social": "-M"},
            "failure_sets": {"living": "shared"}
        },
        {
            "label": "Pretend you've already left",
            "description": "Live in the loft. Very quietly.",
            "success": "Nobody suspects a thing. You live like a ghost, eating leftovers at 3 a.m.",
            "failure": "Your dad finds you in the loft with a camping stove. He doesn't even say anything. He just points.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-S", "money": "+XS"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
            "failure_sets": {"living": "shared"}
        }
    ]
}
