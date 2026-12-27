# The Immovable Coconut

EVENT = {
    "id": "fair_coconut_shy",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Immovable Coconut",
    "description": (
        "Three balls, six coconuts, and a stallholder who has never been seen to replace one. "
        "The middle coconut has moss on it."
    ),
    "options": [
        {
            "label": "Throw as hard as you can",
            "description": "Brute force.",
            "critical_success": "The mossy coconut explodes off its post. The stallholder sits down heavily and pays you not to have another go.",
            "success": "A coconut falls! It's a genuine coconut, and it's yours.",
            "mild_success": "A coconut wobbles and reconsiders. You get a consolation lolly.",
            "mild_failure": "Three clean misses into the canvas.",
            "failure": "Something in your shoulder goes ping.",
            "critical_failure": "The ball bounces off the moss and back into the hot tea of a woman who expects it replaced.",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "-XS", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Study the angles",
            "description": "It's only physics.",
            "critical_success": "Off the pole, off the post, two coconuts. A small man in the crowd takes notes.",
            "success": "Your third ball finds the weak spot. One coconut, scientifically obtained.",
            "mild_success": "Your calculations are nearly right. You clip one.",
            "mild_failure": "While you're still calculating, the stall closes for tea.",
            "failure": "The maths was sound. The arm wasn't.",
            "critical_failure": "You explain your method loudly and then miss so badly that you hit the next stall.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Question the moss",
            "description": "Ask how long it's been there.",
            "critical_success": "The stallholder confesses everything about the glue, begs your silence and gives you a coconut.",
            "success": "You get a long, evasive history of the moss and a free go.",
            "mild_success": "The stallholder says it's decorative. You let it lie.",
            "mild_failure": "He pretends not to hear you over the generator.",
            "failure": "He announces that you're accusing him. The crowd sides with him.",
            "critical_failure": "The moss is a family heirloom. He cries and you have to comfort him all afternoon.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
    ],
}
