# A homemade jetpack built from six leaf blowers and a rucksack.

EVENT = {
    "id": "dare_leaf_blower_jetpack",
    "title": "The Leaf Blower Jetpack",
    "description": (
        "After watching one video online, {name} has gaffer-taped six petrol leaf blowers to a "
        "camping rucksack. It's very loud. It smells of petrol and confidence. The whole street "
        "has come out to watch, and the man at number nine has a fire extinguisher ready.\n\n"
        "The countdown has started. Nobody knows who started it."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Full throttle",
            "description": "All six blowers. Up, up and away.",
            "critical_success": "You lift off, hover over the rooftops and land gently on the village green. The parish council make you an honorary pilot.",
            "success": "You get a good three metres off the ground and land in a hedge. It counts as flight.",
            "mild_success": "You hover at knee height for ten glorious seconds. The crowd goes wild.",
            "mild_failure": "Only the left-hand blowers fire. You spin across the lawn like a firework.",
            "failure": "You go up quite fast, sideways, through next door's conservatory.",
            "critical_failure": "You go up very fast, and the petrol runs out at the top.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Ran out of petrol at the top of a leaf blower jetpack flight",
            "sets": {"personality": {"daring": "+1"}},
            "critical_success_sets": {"flags": ["item_leaf_blower_jetpack"]},
        },
        {
            "label": "Test it on half power",
            "description": "Three blowers. Gentle. Scientific.",
            "critical_success": "A smooth, controlled hover. An engineering student offers to buy the design.",
            "success": "You hop a metre off the ground and land neatly. Proof of concept!",
            "mild_success": "You shuffle along the ground at speed. Not flying, but not nothing.",
            "mild_failure": "The rucksack catches fire. You roll around until it goes out.",
            "failure": "A blower comes loose and hits you round the head.",
            "critical_failure": "Half power turns out to be quite a lot of power.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Found out half power was plenty",
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Strap it to a garden gnome instead",
            "description": "Every space programme starts with a test pilot.",
            "critical_success": "The gnome soars over the street and lands on the church roof. He's still up there, a local landmark.",
            "success": "The gnome flies beautifully across two gardens. The data is very useful.",
            "mild_success": "The gnome hops a bit and falls over. Science.",
            "mild_failure": "The gnome explodes. The crowd is upset. They liked the gnome.",
            "failure": "The gnome goes through the window of the man with the fire extinguisher.",
            "critical_failure": "The gnome was next door's. They want it back, all of it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S", "money": "-S"},
        },
        {
            "label": "Use the leaf blowers to blow leaves",
            "description": "Maybe that's what they're for.",
            "critical_success": "You clear the entire street of leaves in an hour. The neighbours pay you and bring cake.",
            "success": "You clear the garden and the pavement. Everyone's disappointed but the street looks lovely.",
            "mild_success": "You blow the leaves into next door's garden. They're not thrilled, but it's tidy here.",
            "mild_failure": "The crowd boos and goes home. Your rucksack still smells of petrol.",
            "failure": "You blow the leaves into the man at number nine's open front door.",
            "critical_failure": "The man at number nine uses his fire extinguisher on you, out of spite.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "money": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
