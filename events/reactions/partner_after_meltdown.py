# The partner the morning after a stress meltdown.

EVENT = {
    "id": "reaction_partner_after_meltdown",
    "reaction": "meltdown",
    "followup_only": True,
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Morning After",
    "description": (
        "Yesterday you snapped. {partner} saw all of it.\n\n"
        "This morning they're at the kitchen table with two mugs of tea and a very "
        "careful face. 'So,' they say. 'Yesterday.'"
    ),
    "options": [
        {
            "label": "Apologise and explain",
            "conduct": "honest",
            "description": "It's not about them. It's about everything.",
            "critical_success": "You explain everything that's been piling up. {partner} listens, then takes half of it off your plate: the bills, the in-laws, the bin rota. You could cry with relief.",
            "success": "{partner} understands. You make a plan together to make life a bit less much.",
            "mild_success": "{partner} accepts the apology. They're still a bit wary, but you're talking.",
            "mild_failure": "The apology comes out wrong. 'So it IS about me,' they say.",
            "failure": "Explaining the stress stresses you out all over again. The tea goes cold.",
            "critical_failure": "You start explaining and have a smaller meltdown, right there, about the tea.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Book a weekend away",
            "description": "Somewhere with no phone signal.",
            "critical_success": "The cottage is perfect, the signal is non-existent and {partner} is wonderful. You come back a new person, or at least a rested one.",
            "success": "Two days of walks and pub lunches. The stress drains out of you.",
            "mild_success": "It's nice, though you check your phone from the top of a hill. Twice.",
            "mild_failure": "The cottage is damp and the walks are uphill both ways. At least you're together.",
            "failure": "You spend the weekend worrying about what's waiting at home. {partner} notices.",
            "critical_failure": "The coach breaks down halfway. You spend the weekend at a motorway service station eating crisps in silence.",
            "checks": {"money": 1},
            "effects": {"stress": "-L", "happiness": "+M", "money": "-M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "reaction_partner_after_meltdown",
                                "option": "book_a_weekend_away",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Same pub, same walk. {partner} booked your table before you'd finished suggesting it. The stress drains out of you.",
                    "failure": "It's the same pub as last time. Being back only reminds you why you went.",
                }
            ],
        },
        {
            "label": "Pretend it never happened",
            "description": "What meltdown?",
            "critical_success": "{partner} plays along so well that you both start to believe it. You have a lovely, slightly unreal day.",
            "success": "{partner} lets it go. The day goes on like normal. Mostly.",
            "mild_success": "Neither of you mentions it. It sits between you like a cat that wants feeding.",
            "mild_failure": "{partner} keeps glancing at the dent in the wall.",
            "failure": "Pretending is exhausting. You're more wound up by evening than you were yesterday.",
            "critical_failure": "{partner} has printed out a photo of yesterday and stuck it to the fridge. 'Just in case you forget,' it says.",
            "checks": {"stress": -1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
