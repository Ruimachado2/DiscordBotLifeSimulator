# The House Viewing Stampede

EVENT = {
    "id": "college_house_viewing_stampede",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The House Viewing Stampede",
    "description": (
        "You've found a student house for next year. It's cheap, it has a "
        "garden, and the landlord says there are 'only a few other people "
        "viewing'.\n\n"
        "There are sixty other people viewing. They are queuing round the "
        "block with folders. A girl at the front has a deposit in a "
        "lunchbox and a laminated CV."
    ),
    "options": [
        {
            "label": "Charm the landlord",
            "description": "Be memorable. Be lovely.",
            "critical_success": "The landlord loves you so much he knocks fifty pounds off the rent and gives you his mother's casserole recipe. The house is yours, come September.",
            "success": "You make the landlord laugh, and he picks you over the lunchbox girl. You're in, as soon as this year's lot move out.",
            "mild_success": "The landlord remembers you as 'the one with the nice scarf'. It's a start.",
            "mild_failure": "The landlord likes you, but he likes the girl with the laminated CV more.",
            "failure": "You say 'cheers, mate' to the landlord's mother by mistake, and she sits on you, verbally.",
            "critical_failure": "You compliment the damp as 'cosy'. He writes it down and takes the house off the market out of spite.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": 50},
        },
        {
            "label": "Sprint to the front",
            "description": "It's a race. You're fast.",
            "critical_success": "You vault a wheelie bin and a pushchair and reach the front first. The crowd applauds. The landlord cries and promises you the keys for next year.",
            "success": "You outrun everyone to the door, and the landlord, impressed, signs you up on the spot.",
            "mild_success": "You get to second place. A rough second place, but still second.",
            "mild_failure": "You trip on a bin and finish fourteenth with a grazed knee.",
            "failure": "You collide with the lunchbox girl and spill her deposit across the pavement. Everyone helps her pick it up except you.",
            "critical_failure": "You run into a hedge, dislodge a nest, and are chased down the street by a very angry blackbird.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Give up and look online",
            "description": "There must be somewhere else.",
            "critical_success": "You find a lovely flat for next year with a bay window and a cat, for less rent. The cat likes you instantly.",
            "success": "After an hour of scrolling, you find a nice room for next year, with decent housemates. It's a good one.",
            "mild_success": "You find a room that's fine. A bit damp, but fine.",
            "mild_failure": "Every listing is a cupboard, and one is described as a 'cosy storage solution'.",
            "failure": "You email six landlords. Four don't reply and two reply in capital letters.",
            "critical_failure": "You pay a holding fee to a landlord who turns out not to exist. His website vanishes and you spend the evening shaking.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": -200},
        },
        {
            "label": "Team up with the queue",
            "description": "Sixty people could rent a castle.",
            "critical_success": "You rally the queue into one mega-household and sign up for a crumbling mansion with a turret. Sixty housemates. One bathroom. You can't wait for next year.",
            "success": "You gather nine people and sign for a big house together. Next year is going to be lovely, and noisy.",
            "mild_success": "You get four people interested. You'll be sharing a bathroom with strangers, but with friendly ones.",
            "mild_failure": "Everybody agrees in principle and nobody signs a thing. Two of them take your biscuits.",
            "failure": "The group argues about bedrooms for an hour and splits into three factions, none of whom speak to you.",
            "critical_failure": "The queue turns on you after you suggest a rota. You are chased from the viewing by a very polite mob.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Bring {friend} as your reference",
            "description": "Two is a household.",
            "conditions": {"flags": ["best_friend"]},
            "critical_success": "{friend} is so charming that the landlord drops the rent and throws in a garden bench.",
            "success": "{friend} vouches for you with a straight face. You're both in.",
            "mild_success": "You get the house, minus the good bedroom, which is now {friend}'s.",
            "mild_failure": "{friend} tells the story about the fire alarm.",
            "failure": "The landlord offers the room to {friend}, and only {friend}.",
            "critical_failure": "{friend} and the lunchbox girl move in together. Without you.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
