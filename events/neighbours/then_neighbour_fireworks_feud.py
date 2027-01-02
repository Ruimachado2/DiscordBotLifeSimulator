# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_fireworks_feud [neighbours/after_neighbour_fireworks_feud.py]: sit_with_the_tortoise on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_fireworks_feud, when "sit_with_the_tortoise" went well.

EVENT = {
    "id": "then_neighbour_fireworks_feud",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_fireworks_feud",
        "option": "sit_with_the_tortoise",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Word Gets Round",
    "description": "You looked after the tortoise very well. His owners have told everyone, and now **a goldfish, a stick insect and a very old rabbit** need you to look after them.",
    "options": [
        {
            "label": "Take them all in",
            "description": "A full house",
            "critical_success": "All three thrive, their owners are thrilled and your fees add up beautifully.",
            "success": "A busy, happy weekend with a decent envelope or two.",
            "mild_success": "Everyone survives. You're tired.",
            "mild_failure": "The stick insect becomes hard to tell from a stick.",
            "failure": "The rabbit eats a slipper.",
            "critical_failure": "The rabbit chews through your wires, and the goldfish watches.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Just the goldfish",
            "description": "Know your limits",
            "critical_success": "It's the most soothing weekend of your life, and the owner brings you a present.",
            "success": "A calm fish and a calm you.",
            "mild_success": "All fine, though it judges your dinner.",
            "mild_failure": "You overfeed it and worry all night.",
            "failure": "The tank leaks.",
            "critical_failure": "The tank cracks and you carry the fish about in a teapot.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Stop while you're ahead",
            "key": "retire_undefeated",
            "description": "One tortoise is enough",
            "critical_success": "They understand completely, and the tortoise's owners send round a cake to thank you for your help.",
            "success": "You keep your perfect record.",
            "mild_success": "They're a bit put out, but fine.",
            "mild_failure": "The rabbit's owner asks three more times.",
            "failure": "They leave the stick insect on your mat.",
            "critical_failure": "Word gets round that you're only fond of tortoises, and it causes offence.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": 15, "social": "-S"},
        },
    ],
}
