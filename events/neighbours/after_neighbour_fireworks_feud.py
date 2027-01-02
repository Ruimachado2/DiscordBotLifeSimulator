# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_fireworks_feud [neighbours/fireworks_feud.py]: join_the_party on a win (in 2 to 8 days)
# May book:
#   then_neighbour_fireworks_feud [neighbours/then_neighbour_fireworks_feud.py]: sit_with_the_tortoise on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_fireworks_feud, when "join_the_party" went well.

EVENT = {
    "id": "after_neighbour_fireworks_feud",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_fireworks_feud",
        "option": "join_the_party",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Tortoise Sitter",
    "description": "You went to the neighbours' party for their 60-year-old tortoise and **had a nice time**. Now they are going away for two nights, and they ask if you would look after the tortoise.",
    "options": [
        {
            "label": "Sit with the tortoise",
            "description": "Lettuce at noon. No sudden moves.",
            "critical_success": "The tortoise thrives, and the grateful neighbours come home with a generous envelope.",
            "success": "A peaceful two days of chewing.",
            "mild_success": "All is well, though he stares.",
            "mild_failure": "He goes missing for an afternoon inside one small room.",
            "failure": "He bites your toe over a late lettuce.",
            "critical_failure": "He burrows out, and you replace the whole flowerbed.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take him for a walk",
            "description": "He is 60. He could use the air.",
            "critical_success": "You stroll the whole street together, and everyone stops to make a fuss. Splendid exercise, eventually.",
            "success": "A slow, pleasant outing.",
            "mild_success": "You get as far as the gate.",
            "mild_failure": "He turns round at the gate and takes an hour back.",
            "failure": "He heads for the road and you spend all day turning him.",
            "critical_failure": "He eats a prize flower and you are presented with the bill.",
            "effects": {"social": "+S", "health": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Suggest they ask someone else",
            "description": "Too much responsibility for one shell.",
            "critical_success": "They find a cousin, and bring you back a stick of rock for your honesty.",
            "success": "They understand and ask elsewhere.",
            "mild_success": "They understand, mostly.",
            "mild_failure": "They leave him on your step while they find someone.",
            "failure": "The tortoise hears, and turns his back.",
            "critical_failure": "Nobody else will, and they cancel the trip within your earshot, at length.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
