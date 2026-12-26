EVENT = {
    "id": "flumpania_soup_war",
    "title": "The Soup War",
    "place": "flumpania",
    "description": (
        "The neighbouring village has declared war again. Nobody remembers "
        "why. Both sides are lining up their cauldrons on the hill, and "
        "someone has handed you a ladle and a saucepan helmet."
    ),
    "options": [
        {
            "label": "Join the soup brigade",
            "description": "For Flumpania! And for soup!",
            "critical_success": "You lead a daring charge with a cauldron of leek and potato. The enemy surrenders, soggy and grateful. You're a war hero.",
            "success": "You fling soup bravely and hit three enemy generals. Flumpania wins. You're toasted with soup.",
            "mild_success": "You fling soup, mostly forwards. The war ends in a draw and everyone has a picnic.",
            "mild_failure": "You get a full ladle of gazpacho in the face. It's cold. It's meant to be. You still hate it.",
            "failure": "You're hit by a flying cauldron. The soup was minestrone. You're carried off the hill on a stretcher made of bread.",
            "critical_failure": "You're hit by the enemy's secret weapon: boiling French onion. You spend days in the soup hospital. They only serve soup.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-L"},
        },
        {
            "label": "Negotiate a peace",
            "description": "Surely two villages can share one soup.",
            "critical_success": "You broker the Treaty of the Shared Pot. Both villages weep, embrace and invent a new soup together. They name it after you.",
            "success": "You get both sides to agree on a ceasefire and a recipe swap. Peace in our time. And croutons.",
            "mild_success": "A truce, for now. Both sides grumble, but nobody throws anything. A good day.",
            "mild_failure": "Your peace talks collapse over whether soup should have bits in it. The war goes on.",
            "failure": "Both sides decide they hate you more than each other. They unite and pelt you with soup.",
            "critical_failure": "You accidentally insult both villages' grandmothers. The war is now a war against you. You hide for a day in a cellar.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Sell soup to both sides",
            "description": "Wars are thirsty work. And hungry work.",
            "critical_success": "You corner the soup market on both sides of the hill. When the war ends, you're the richest person in the valley.",
            "success": "You make a tidy profit from both armies. Nobody notices you're selling them their own soup back.",
            "mild_success": "You sell a few bowls. Small profit, small guilt.",
            "mild_failure": "Both sides have plenty of soup. That's the whole problem. You sell nothing and carry a heavy pot home.",
            "failure": "Both sides find out you're selling to the enemy. Your pot is confiscated and your stall is soup now.",
            "critical_failure": "Accused of treason by both villages at once, you're fined twice and made to wash every cauldron on the hill.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": "-S", "failure": "-XS"},
            "effects": {"money": "+M", "happiness": "+XS"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"money": "-M"},
        },
    ],
}
