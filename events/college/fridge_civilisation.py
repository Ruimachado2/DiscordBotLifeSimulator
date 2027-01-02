# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   college_yoghurt_embassy [college/yoghurt_embassy.py]: become_their_god on a win (in 3 to 9 days)
# --- End of story links ---

# The Civilisation in the Shared Fridge

EVENT = {
    "id": "college_fridge_civilisation",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Civilisation in the Shared Fridge",
    "description": (
        "Nobody has cleaned the shared fridge in your student flats since September. Inside, tiny people made of old food have built a society. The yoghurts have built a small city. The cheese has a parliament. A mouldy lasagne appears to be their king.\n\nThis morning they put up a flag. It says 'NO MORE MILK THEFT'."
    ),
    "options": [
        {
            "label": "Clean the fridge",
            "description": "Gloves on. It's them or you.",
            "critical_success": "You clean it in one heroic hour. The flat throws you a party, and the king lasagne is given a proper burial.",
            "success": "A sparkling fridge. The civilisation is no more. You feel a strange guilt.",
            "mild_success": "You clean half of it. The yoghurts retreat to the vegetable drawer and plot.",
            "mild_failure": "The cheese parliament sees you coming and throws olives at you.",
            "failure": "The smell knocks you flat. You wake up two days later with a craving for mould.",
            "critical_failure": "The civilisation fights back. The flatmates find you inside the fridge, with the yoghurts, being worshipped.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"health": "-L"},
        },
        {
            "label": "Become their god",
            "conduct": "kind",
            "description": "You give them light every time you open the door.",
            "critical_success": "The fridge people worship you. Your food is never stolen again, and they sing hymns when you want a snack.",
            "success": "The yoghurts bow when you open the door. It's very good for your confidence.",
            "mild_success": "Some worship you. Others worship the fridge light. They split into two religions.",
            "mild_failure": "They decide your flatmate is a better god because he has more snacks.",
            "failure": "They demand a sacrifice. They mean your cheese. They get it.",
            "critical_failure": "They demand a bigger sacrifice. They mean your flatmate. Your flatmate is not pleased.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Eat the king",
            "description": "Show them who is boss. Over the lasagne.",
            "critical_success": "You eat the king and his power passes to you. You can now tell exactly how long anything has been in the fridge, by smell.",
            "success": "You eat the lasagne. It's surprisingly good. The civilisation collapses into chaos and then goes very quiet.",
            "mild_success": "Half the king. The rest escapes to the freezer and starts again.",
            "mild_failure": "You're ill for a week and the yoghurts throw a party.",
            "failure": "The lasagne fights back on its way down. You're in hospital, and the lasagne is in the paper.",
            "critical_failure": "The king will not be eaten. The king does the eating.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "health": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Ate the king of the fridge civilisation",
        },
        {
            "label": "Buy a mini fridge for your room",
            "description": "Let them have the big one.",
            "critical_success": "Your mini fridge is perfect, quiet and only yours. Peace, at last. It hums you to sleep.",
            "success": "A little fridge, a lot of peace. The kitchen is their problem now.",
            "mild_success": "It's small and noisy, but your milk is safe.",
            "mild_failure": "It doesn't fit under your desk, so you use it as a bedside table that hums.",
            "failure": "The fridge civilisation sends colonists to your mini fridge.",
            "critical_failure": "The mini fridge breaks on day one and your room smells of warm cheese until summer.",
            "checks": {"money": 1},
            "effects": {"stress": "-M", "happiness": "+S", "money": "-M"},
            "failure_effects": {"stress": 15},
        },
    ],
}
