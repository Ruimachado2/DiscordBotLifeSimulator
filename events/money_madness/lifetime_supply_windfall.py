# A Lifetime Supply of Spoons

EVENT = {
    "id": "money_lifetime_supply",
    "min_age": 16,
    "max_age": 100,
    "weight": 0.5,
    "title": "A Lifetime Supply of Spoons",
    "description": (
        "You entered a competition on the back of a cereal box years ago "
        "and completely forgot about it. This morning a lorry pulls up "
        "outside your home.\n\n"
        "You have won a lifetime supply of left-handed decorative spoons. "
        "That's 80,000 spoons. They are being unloaded onto your lawn as "
        "we speak."
    ),
    "options": [
        {
            "label": "Sell them online",
            "description": "Someone out there needs a spoon.",
            "success": (
                "It turns out left-handed decorative spoons are a niche "
                "collector's item. A spoon enthusiast in another country "
                "buys 5,000 of them and calls you 'a hero of cutlery'."
            ),
            "failure": (
                "You list one spoon. Nobody buys it. You list a thousand "
                "spoons. A buyer sends you 2,000 more spoons by mistake. "
                "The lawn is now mostly spoon."
            ),
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": 12, "happiness": 5}
        },
        {
            "label": "Build a spoon fortress",
            "description": "Your home is a castle. Of spoons.",
            "success": (
                "Your gleaming spoon fortress becomes a tourist attraction. "
                "Coaches arrive. You charge admission and sell spoon-shaped "
                "postcards."
            ),
            "failure": (
                "On a sunny afternoon the fortress focuses sunlight like a "
                "giant mirror and sets fire to your neighbour's hedge. He "
                "has not spoken to you since. Except to say 'spoons'."
            ),
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": 10, "money": 6, "social": 4}
        },
        {
            "label": "Become a spoon musician",
            "description": "80,000 spoons. One orchestra.",
            "success": (
                "You master spoon percussion and form 'The Cutlery Chaos'. "
                "Your first gig sells out and someone throws a fork on stage "
                "in tribute."
            ),
            "failure": (
                "You practise for 14 hours straight. The entire street signs "
                "a petition. Your cat moves out. Your rhythm is still, "
                "objectively, terrible."
            ),
            "checks": {"happiness": 1, "social": 1},
            "effects": {"social": 10, "happiness": 8}
        },
        {
            "label": "Demand they take them back",
            "description": "You never asked for this.",
            "success": (
                "The cereal company apologises and swaps your prize for a "
                "cash voucher and a single, very nice spoon. Peace returns."
            ),
            "failure": (
                "They agree to take back the spoons but not the 'lifetime' "
                "part. Every month for the rest of your life, a lorry will "
                "arrive with 80,000 more."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": 6, "stress": -8}
        }
    ]
}
