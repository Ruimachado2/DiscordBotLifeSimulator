# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   relationship_gift_receipt [relationships/gift_receipt.py]: say_nothing_wear_the_jumper on a win (in 2 to 8 days)
# --- End of story links ---

# Follows relationship_gift_receipt, when "say_nothing_wear_the_jumper" went well.

EVENT = {
    "id": "after_relationship_gift_receipt",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "relationship_gift_receipt",
        "option": "say_nothing_wear_the_jumper",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "A Nose for the Occasion",
    "description": "Everyone has heard about you in **the reindeer jumper with the light-up nose**, and now people want you. The carol singers have lost their lantern, and their leader is looking thoughtfully at your chest.",
    "options": [
        {
            "label": "Lead the carols",
            "description": "Be the light they need.",
            "critical_success": "Doors fly open all down the street and the collecting tin overflows. They give you a share.",
            "success": "You guide them safely round every icy step.",
            "mild_success": "You light the way, mostly for yourself.",
            "mild_failure": "The nose flashes in time with nothing.",
            "failure": "The battery dies in the darkest bit of the lane.",
            "critical_failure": "The nose breaks with a spark while you're hitting a high note, and you sing the rest slightly smoking.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Rent out the jumper",
            "description": "They can have it for the evening.",
            "critical_success": "They pay well and return it washed, with a mince pie in each sleeve.",
            "success": "A fair fee and the jumper comes home safe.",
            "mild_success": "It comes home smelling of soup.",
            "mild_failure": "They pay in chocolate coins.",
            "failure": "It comes home with one antler.",
            "critical_failure": "It comes home as a scarf. A short one.",
            "effects": {"money": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"mild_success": "+XS"},
        },
        {
            "label": "Keep the nose to yourself",
            "description": "Some lights aren't for sharing.",
            "critical_success": "You spend the night in, reading by your own jumper. Bliss.",
            "success": "A quiet evening, gently lit.",
            "mild_success": "You stay in, feeling slightly mean.",
            "mild_failure": "They sing outside your window anyway, pointedly.",
            "failure": "The neighbours hear you refused and tell each other.",
            "critical_failure": "They surround the house and sing until the nose gives in and flashes on its own.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "selfish",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
    ],
}
