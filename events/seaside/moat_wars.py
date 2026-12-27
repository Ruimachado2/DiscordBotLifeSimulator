# Moat Wars

EVENT = {
    "id": "sea_moat_wars",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Moat Wars",
    "description": (
        "A retired engineer three windbreaks along has built a sandcastle with working drawbridge "
        "and keeps glancing at your patch of beach. The tide is on its way."
    ),
    "options": [
        {
            "label": "Out-build him",
            "description": "Turrets. Many turrets.",
            "critical_success": "Your fortress outlasts the tide and the engineer salutes you with his spade.",
            "success": "A handsome castle. He pretends not to look.",
            "mild_success": "A decent mound with a flag. It holds its own.",
            "mild_failure": "Your tower collapses just as he strolls past.",
            "failure": "The sea takes yours first. His still has a flag flying.",
            "critical_failure": "You dig so eagerly that you vanish to the waist and need a lifeguard.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Sabotage the drawbridge",
            "description": "A single, well-aimed bucket.",
            "critical_success": "A perfect crime. His walls fall and the whole beach blames a wave.",
            "success": "The drawbridge is out of order. He is baffled.",
            "mild_success": "You dent a turret before losing your nerve.",
            "mild_failure": "You miss and water your own towel.",
            "failure": "He catches you bucket in hand and tells your whole row of deckchairs.",
            "critical_failure": "You trip through both castles, his windbreak and a family picnic.",
            "conditions": {"personality": {"daring": {"min": 1}}},
            "effects": {"happiness": "+L"},
            "failure_effects": {"social": "-M"},
            "sets": {"flags": ["mood_smug"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Join forces",
            "description": "One kingdom, two spades.",
            "critical_success": "Together you build a city with a canal system. The local paper sends a photographer.",
            "success": "A splendid joint castle and a shared flask.",
            "mild_success": "He lets you fetch water.",
            "mild_failure": "He has very firm ideas about your moat.",
            "failure": "A dispute over the gatehouse ends the alliance.",
            "critical_failure": "He claims the whole thing and annexes your towel.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
