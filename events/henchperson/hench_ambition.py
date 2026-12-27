# The henchperson (engine/henchperson.py) gets ideas above their station.

EVENT = {
    "id": "hench_ambition",
    "title": "{hench} Has Been Practising Your Signature",
    "description": (
        "You find a notebook in {hench}'s bag. Page after page of your signature, "
        "getting better each time. At the back, a list: 'MY FIVE-YEAR PLAN. 1. Become "
        "the boss. 2. Become the boss's house. 3. Become the boss.'\n\n"
        "{hench} is standing right behind you. 'Ah,' they say."
    ),
    "conditions": {"flags": ["has_henchperson"]},
    "options": [
        {
            "label": "Promote them to partner in crime",
            "description": "If you can't beat them, make them a business partner.",
            "critical_success": "{hench} is overwhelmed. 'Partners?' You start a small, slightly shady business together and it makes real money. Loyal for life.",
            "success": "You go into business together: dog walking, mostly. It pays, and {hench} is much more loyal.",
            "mild_success": "The partnership works, sort of. {hench} is happier, and more loyal.",
            "mild_failure": "The business fails in a week. {hench} blames you. Less loyal.",
            "failure": "{hench} runs the business into the ground and you pay the debts. Less loyal, too.",
            "critical_failure": "{hench} sells the business to your rival and keeps the money. Less loyal.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-M"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Laugh it off",
            "description": "Everyone has a five-year plan. Yours is mostly crisps.",
            "critical_success": "You laugh, {hench} laughs, and somehow you both end up crying with laughter. The plan goes in the bin.",
            "success": "You laugh. {hench} laughs, nervously. Things go back to normal, mostly.",
            "mild_success": "You laugh. {hench} doesn't. But they put the notebook away.",
            "mild_failure": "You laugh. {hench} writes 'LAUGHED' in the notebook. Less loyal.",
            "failure": "You laugh, and {hench} adds a sixth step to the plan. Less loyal.",
            "critical_failure": "You laugh, and the next morning {hench} is sitting in your chair, wearing your dressing gown. Less loyal.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Fire them on the spot",
            "description": "Nobody becomes the boss's house.",
            "critical_success": "{hench} hands over the notebook, bows, and leaves without a fuss. You're safe, and alone.",
            "success": "{hench} leaves, muttering. You change the locks. You're safe.",
            "mild_success": "{hench} leaves, but they keep a key. You find out later. You change the locks.",
            "mild_failure": "{hench} leaves with a dramatic speech about 'the revolution'. The neighbours clap. For them.",
            "failure": "{hench} leaves and takes your best coat, your umbrella and your signature.",
            "critical_failure": "{hench} leaves and immediately signs your name on a lot of things. Expensive things.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "sets": {"flags": ["-has_henchperson"]},
            "failure_sets": {"flags": ["-has_henchperson"]},
        },
        {
            "label": "Pretend you didn't see anything",
            "conduct": "shifty",
            "description": "Put the notebook back. Whistle.",
            "critical_success": "{hench} is so relieved they work twice as hard for a week to make up for it.",
            "success": "You both pretend nothing happened. It's awkward, but fine.",
            "mild_success": "Nothing happened. Nothing happened. Nothing happened.",
            "mild_failure": "{hench} knows you saw. You know they know. Less loyal.",
            "failure": "{hench} now signs your birthday cards for you. Less loyal, and a bit creepy.",
            "critical_failure": "You wake up and {hench} has your haircut. Less loyal.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
    ],
}
