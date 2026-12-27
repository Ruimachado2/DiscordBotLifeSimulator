# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_wrong_chat [gadgets/wrong_chat.py]: stand_by_every_word on a big win (in 2 to 6 days)
# --- End of story links ---

# Derek's Second Edition

EVENT = {
    "id": "tech_derek_loaf",
    "title": "Derek's Second Edition",
    "description": "Derek is at the door with a tea towel over something. Since what you said in the group chat, he has made a new banana bread. He'd like your honest opinion. Your honest one.",
    "after": {
        "event": "tech_wrong_chat",
        "option": "stand_by_every_word",
        "outcome": "big_win",
        "in_days": [
            2,
            6,
        ],
    },
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "options": [
        {
            "label": "Be honest again",
            "conduct": "honest",
            "description": "It got you this far.",
            "critical_success": "It's superb, you say so, and you mean it. Derek cries, and names the recipe after you.",
            "success": "It's much better, and you can say it with a clear conscience.",
            "mild_success": "'Better,' you say. Derek thinks about that for a long time.",
            "mild_failure": "It's still dry. Derek asks for a glass of water on your behalf.",
            "failure": "Derek takes the loaf back under its tea towel and leaves.",
            "critical_failure": "You say it's the worst yet. The group chat hears within the minute.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Tell him it's wonderful",
            "description": "Whatever it's like.",
            "critical_success": "He believes you utterly and leaves you the loaf, which turns out to be wonderful after all.",
            "success": "He goes away glowing. Kindness wins.",
            "mild_success": "He believes about half of it.",
            "mild_failure": "He brings two more the next morning.",
            "failure": "He knows. 'You've changed,' he says.",
            "critical_failure": "He enters it in the show on your say-so, and the judges ask who told him that.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Offer to bake it with him",
            "description": "Side by side.",
            "critical_success": "Between you, you invent a loaf so moist that a man from a shop offers to buy the recipe.",
            "success": "A lovely floury afternoon and a really decent loaf.",
            "mild_success": "It's decent. You both blame the oven for the rest.",
            "mild_failure": "You disagree about sultanas.",
            "failure": "It comes out like a roof tile.",
            "critical_failure": "The oven door falls off, and it was your oven.",
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
