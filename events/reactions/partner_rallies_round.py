# The partner notices the character has sunk into depression.

EVENT = {
    "id": "reaction_partner_rallies_round",
    "reaction": "depressed",
    "followup_only": True,
    "conditions": {"partner": ["dating", "married"]},
    "title": "{partner} Has Noticed",
    "description": (
        "{partner} has been watching you for a while: the long silences, the cold tea, "
        "the way you've stopped laughing at their terrible jokes.\n\n"
        "This morning there's a note on the pillow: 'I'm worried about you. Can we talk?'"
    ),
    "options": [
        {
            "label": "Talk to them, properly",
            "description": "Say the scary bit out loud.",
            "critical_success": "You talk for hours. {partner} doesn't try to fix it, they just listen, and you feel lighter than you have in months. They book you a doctor's appointment and come with you.",
            "success": "It's hard to say, but you say it. {partner} hugs you for a very long time. Things feel a little less heavy.",
            "mild_success": "You manage a few sentences. It's not everything, but {partner} knows now, and that helps.",
            "mild_failure": "You start, then can't. 'I'm fine,' you say. {partner} doesn't believe you, but lets it go.",
            "failure": "The talk turns into a row about the washing up. Neither of you meant it to.",
            "critical_failure": "You say something cruel that you don't mean. {partner} goes for a long walk. You feel worse than ever.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"gloom": "-3"},
            "text_variants": [
                {
                    "conditions": {
                        "partner": "married",
                    },
                    "success": "You say it, the whole lot. {partner} reminds you of the bit in the vows about this. Things feel lighter.",
                    "mild_success": "You manage half of it. {partner} says there's no rush, you're married, there's years.",
                },
            ],
        },
        {
            "label": "Let them plan a day out",
            "description": "You don't have to do anything. Just turn up.",
            "critical_success": "{partner} has planned a perfect day: the seaside, chips, a donkey called Kevin. You laugh for the first time in weeks.",
            "success": "A day out with {partner}, no pressure. The fresh air does more than you expected.",
            "mild_success": "You go, and it's nice, mostly. You're tired by three, but you went.",
            "mild_failure": "It rains. {partner} tries so hard to make it fun that you feel guilty.",
            "failure": "You cancel at the last minute. {partner} says it's fine. It isn't, quite.",
            "critical_failure": "The day out is a disaster (a wasp, a missed train, a seagull). You both come home in silence.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S", "money": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"gloom": "-2"},
        },
        {
            "label": "Tell them you're fine",
            "description": "You're not, but it's easier.",
            "critical_success": "Saying 'I'm fine' with a smile almost makes it true for an afternoon. {partner} makes your favourite dinner anyway.",
            "success": "{partner} doesn't push. They just make more cups of tea than usual.",
            "mild_success": "{partner} nods and leaves it, for now. They'll ask again.",
            "mild_failure": "{partner} looks hurt that you won't tell them. Now you feel bad about that too.",
            "failure": "You can tell {partner} is worried, and you're worried about them being worried.",
            "critical_failure": "{partner} tells your mum. Your mum tells everyone. Everyone is very, very kind at you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
