# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_pogo_commute [daredevils/pogo_commute.py]: pogo_all_the_way_to_town on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_pogo_commute, when "pogo_all_the_way_to_town" went badly.

EVENT = {
    "id": "after_dare_pogo_commute_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_pogo_commute",
        "option": "pogo_all_the_way_to_town",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Stick for Sale",
    "description": "The pogo stick has been leaning by the door since your trip to town went so badly. Someone has knocked, **wanting to buy it**, and they seem very keen.",
    "options": [
        {
            "label": "Sell it dearly",
            "description": "It's a vintage item",
            "critical_success": "You tell its story so well that they pay a fortune. It's gone, and you're rich by pogo standards and most other standards too.",
            "success": "A good price. The bell goes with it.",
            "mild_success": "You get your pound back and a little extra.",
            "mild_failure": "They make you lower the price to a packet of mints.",
            "failure": "They try it in your hall first.",
            "critical_failure": "They bounce through your light fitting and leave without paying.",
            "critical_success_effects": {"money": 200},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Give it a rematch",
            "description": "It won't beat you twice",
            "critical_success": "You bounce to town and back without a slip. People applaud from the bus.",
            "success": "You make it, legs wobbling, pride restored.",
            "mild_success": "You make it halfway, which is something.",
            "mild_failure": "The stick does whatever it likes.",
            "failure": "Into a hedge. Despair.",
            "critical_failure": "You bounce into a stall of eggs and pay for the lot.",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Warn them honestly",
            "description": "It has a mind of its own",
            "critical_success": "They're so touched by your honesty that they take it and leave you a cake.",
            "success": "They thank you and take it carefully.",
            "mild_success": "They think it over and take the bell only.",
            "mild_failure": "They think you're trying to push the price up.",
            "failure": "They leave, and the stick stays, looking pleased with itself.",
            "critical_failure": "You act out your journey too well and land in the umbrella stand.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "conduct": "honest",
        },
    ],
}
