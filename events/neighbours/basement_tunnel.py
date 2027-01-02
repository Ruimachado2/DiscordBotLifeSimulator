# The Basement Extension

EVENT = {
    "id": "neighbour_basement_tunnel",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Basement Extension",
    "description": (
        "Your neighbour has been building a basement extension for two "
        "years. This morning a drill bit came up through your kitchen "
        "floor, followed by a man in a hard hat who said 'Oh. Sorry.'\n\n"
        "There's now a tunnel under your house. It goes a long way down. "
        "You can hear what might be a brass band at the bottom."
    ),
    "options": [
        {
            "label": "Explore the tunnel",
            "description": "Torch, sandwiches, a good pair of shoes.",
            "critical_success": "At the bottom you find an underground village of very polite moles who give you a bag of gold coins and a lovely scone.",
            "success": "The tunnel leads to a forgotten Victorian railway station full of lost umbrellas. You sell three on the way back.",
            "mild_success": "It's a long way down, but you find the brass band. They're builders on their lunch break. Nice tune.",
            "mild_failure": "You get lost for six hours and come out in the next town's leisure centre.",
            "failure": "The tunnel caves in behind you. You dig your way out with a teaspoon. It takes days.",
            "critical_failure": "You go too deep and the tunnel falls on you. The brass band plays as you die.",
            "checks": {"fitness": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Went down the neighbour's tunnel and the band played as they went",
        },
        {
            "label": "Demand they fill it in",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "home_creeping_extension"}]},
                    "success": "You've had enough of things growing into your house. They fill it in and apologise with a bottle of wine.",
                    "failure": "They fill in their side. But building work round here has a habit of growing, and a new extension starts growing down into your hole.",
                }
            ],
            "description": "It's your kitchen.",
            "critical_success": "The neighbour fills it in, retiles your kitchen and throws in a dishwasher out of guilt.",
            "success": "They fill it in and apologise with a bottle of wine. Your floor is better than before.",
            "mild_success": "They fill it in, mostly. There's a small dip in the floor where things roll to.",
            "mild_failure": "They fill it in with the wrong stuff. Your kitchen now smells of jelly.",
            "failure": "They fill it in from their side and leave a hole on yours. It's a nice hole, at least.",
            "critical_failure": "They fill it in with concrete, including your fridge. You'll never see those yoghurts again.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Turn it into a wine cellar",
            "description": "Make something good out of it.",
            "critical_success": "The tunnel keeps wine at the perfect temperature. A wine expert visits and offers to buy your house.",
            "success": "You fit some shelves and it's the best cellar on the street. Everyone wants an invite.",
            "mild_success": "It works as a cellar, but the moles keep borrowing bottles.",
            "mild_failure": "The bottles all roll down the tunnel and into the darkness. You hear a faint 'cheers'.",
            "failure": "The cellar floods. You now have a wine pond and a very cheerful frog.",
            "critical_failure": "You spend a fortune on wine and the tunnel swallows the lot, and the shelves.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "happiness": "+L", "social": "+M"},
        },
        {
            "label": "Pretend it isn't there",
            "description": "Put a rug over it.",
            "critical_success": "The rug works perfectly. Nobody ever notices, and the brass band is quite soothing at night.",
            "success": "The rug hides it nicely. The odd draught is the only clue.",
            "mild_success": "It's fine, until someone steps on the rug. You've lost two visitors so far, but they came back.",
            "mild_failure": "The rug keeps getting sucked into the tunnel. You've bought four.",
            "failure": "A neighbour comes in to ask about the draught, stands on the rug and disappears. She comes back up an hour later, very cross.",
            "critical_failure": "Next door's cat goes into the tunnel and returns a week later in charge of the moles. It no longer respects you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-S"},
        },
    ],
}
