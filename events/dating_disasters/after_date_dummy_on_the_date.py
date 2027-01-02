# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_dummy_on_the_date [dating_disasters/dummy_on_the_date.py]: order_a_pudding_for_mr_biscuit on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows date_dummy_on_the_date, when "order_a_pudding_for_mr_biscuit" went badly.

EVENT = {
    "id": "after_date_dummy_on_the_date",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_dummy_on_the_date",
        "option": "order_a_pudding_for_mr_biscuit",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": "single"},
    "title": "A Letter from Mr Biscuit",
    "description": "The pudding you ordered for Mr Biscuit caused no end of trouble. Now a tiny envelope has arrived, in very wooden handwriting: **'Sir or Madam. About the pudding. I challenge you to a duel. Signed, B.'**",
    "options": [
        {
            "label": "Accept the duel",
            "description": "Puddings at dawn.",
            "critical_success": "You win by a whole trifle. Mr Biscuit bows stiffly, and pays up what he wagered.",
            "success": "You beat a dummy at pudding. Honour is restored all round.",
            "mild_success": "A draw, on account of custard.",
            "mild_failure": "He has a mouth that opens very wide.",
            "failure": "You're beaten by someone with no stomach.",
            "critical_failure": "The fight gets out of hand and the café charges you for the ceiling.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Write a humble reply",
            "description": "In very small letters.",
            "critical_success": "He's so touched that he writes back with a voucher for dinner and his warmest regards.",
            "success": "Apology accepted. You feel strangely relieved.",
            "mild_success": "He accepts it, apart from your spelling.",
            "mild_failure": "He replies with nine pages about blazers.",
            "failure": "He sends it back marked in red crayon.",
            "critical_failure": "He reads it aloud at the bistro, doing your voice.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Get a dummy lawyer",
            "description": "Fight wood with wood.",
            "critical_success": "Your sock argues the case so well that Mr Biscuit settles out of court, in cash.",
            "success": "Case dismissed. The sock is very pleased with itself.",
            "mild_success": "Both sides run out of voice.",
            "mild_failure": "Your sock changes sides.",
            "failure": "You're fined for being rude to a pudding.",
            "critical_failure": "The case is heard in the launderette and your lawyer goes in the wash with your best jumper.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
