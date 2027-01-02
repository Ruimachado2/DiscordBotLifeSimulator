# The Last Flake

EVENT = {
    "id": "sea_last_flake",
    "title": "The Last Flake",
    "description": "There is one chocolate flake left in the van. You are next. Behind you is a very small child, and behind the child, a goose.",
    "options": [
        {
            "label": "Claim the flake",
            "description": "A queue is a queue.",
            "critical_success": "It's the finest flake of your life, and the van man is so moved by your joy that your next cornet is on him.",
            "success": "Crumbly, glorious and yours.",
            "mild_success": "You get it, though half drops off.",
            "mild_failure": "The child stares at you until it tastes of nothing.",
            "failure": "The goose takes the whole cornet.",
            "critical_failure": "The goose takes the cornet, then your chips, then your dignity.",
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conduct": "selfish",
            "standing": {
                "critical_failure": {
                    "geese": "-1",
                },
            },
        },
        {
            "label": "Give it to the child",
            "description": "Be the bigger person.",
            "critical_success": "The child's gran turns out to own the van, and you're given free ices and a voucher.",
            "success": "The child beams and you feel ten feet tall.",
            "mild_success": "The child takes it with deep suspicion.",
            "mild_failure": "The child drops it at once.",
            "failure": "The child says they wanted strawberry, loudly.",
            "critical_failure": "The goose takes the flake from the child and everyone blames you.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
                "money": "-XS",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "conduct": "kind",
            "money_gained": {
                "critical_success": "+XS",
            },
        },
        {
            "label": "Let the goose have it",
            "description": "Diplomacy.",
            "critical_success": "The goose bows, and later a coin appears on your towel. You are a friend of the flock.",
            "success": "The goose accepts your gift with very serious manners.",
            "mild_success": "The goose takes it without a glance.",
            "mild_failure": "The goose wanted a wafer.",
            "failure": "The goose takes your wallet along with it.",
            "critical_failure": "You've started something: the goose expects one daily and has told the others.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "success": {
                    "geese": "+1",
                },
                "critical_success": {
                    "geese": "+2",
                },
                "failure": {
                    "geese": "-1",
                },
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "money_lost": {
                "failure": "-S",
            },
        },
        {
            "label": "Split it three ways",
            "description": "With a lolly stick.",
            "critical_success": "A perfect cut. The queue applauds and the van man gives you your money back.",
            "success": "Everyone gets a fair third, and nobody pecks.",
            "mild_success": "It's two crumbs and a stick.",
            "mild_failure": "It shatters.",
            "failure": "The stick goes in your thumb.",
            "critical_failure": "All three of you fight, and you lose to both.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "health": -15,
                "social": "-XS",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
        },
    ],
}
