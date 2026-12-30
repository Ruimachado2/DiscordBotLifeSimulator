# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_ail_toothache [ailments/after_ail_toothache.py]: try_old_agnes_s_clove_remedy on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_ail_toothache, when "try_old_agnes_s_clove_remedy" went well.

EVENT = {
    "id": "then_ail_toothache",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_ail_toothache",
        "option": "try_old_agnes_s_clove_remedy",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Clove Jar",
    "description": "**Old Agnes's clove paste** helped your tooth, and there's still plenty in the jar. Word has got round, and someone with a sore gum is knocking at your door with a spoon.",
    "options": [
        {
            "label": "Share it freely",
            "description": "A dab each and no charge.",
            "critical_success": "You dab half the street better. They leave pies on your step for days.",
            "success": "Grateful faces and a lovely warm feeling.",
            "mild_success": "It helps a bit, and they keep your spoon.",
            "mild_failure": "You give a very large dab. They can't feel their lips and are not pleased.",
            "failure": "The jar slips and the whole hall smells of clove.",
            "critical_failure": "Your tooth twinges just as the last of the paste goes.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Sell it by the dab",
            "description": "A penny a mouthful.",
            "critical_success": "The queue is long and your pockets jingle. Agnes herself would approve.",
            "success": "A tidy little sum from a tiny jar.",
            "mild_success": "One customer, who haggles.",
            "mild_failure": "They say it's just chutney and won't pay.",
            "failure": "A dissatisfied customer wants a refund and a bit extra.",
            "critical_failure": "The jar breaks, and so does a customer's patience.",
            "effects": {"money": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Work out the recipe",
            "description": "One sniff at a time.",
            "critical_success": "You crack it, down to the pinch of pepper. You'll never be short of paste again.",
            "success": "You note down most of it and feel very clever.",
            "mild_success": "You get the cloves. The rest is a mystery.",
            "mild_failure": "Your version tastes of soap.",
            "failure": "The pan catches and the kitchen smells for a week.",
            "critical_failure": "Your batch glues your teeth together.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
