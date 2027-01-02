# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_bagging_area [gadgets/bagging_area.py]: confess_to_everything on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows tech_bagging_area, when "confess_to_everything" went badly.

EVENT = {
    "id": "after_tech_bagging_area_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_bagging_area",
        "option": "confess_to_everything",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Offers Just for You",
    "description": "The self-checkout heard every word of your confession, and it seems it passed them on. The shop's loyalty scheme has started sending you **offers just for you**, such as half price on 'guilt biscuits'.",
    "options": [
        {
            "label": "Use every coupon",
            "description": "If they know, you may as well save.",
            "critical_success": "The till is so pleased that it gives you the whole trolley at a discount and money back.",
            "success": "Real bargains. Your secrets are paying off.",
            "mild_success": "A few pence off some biscuits.",
            "mild_failure": "The coupons are read aloud at the till.",
            "failure": "They only work if you buy twelve.",
            "critical_failure": "The till announces your confession with each coupon and you abandon a full trolley you've paid for.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": -90},
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Complain at the desk",
            "description": "Demand they forget what you said.",
            "critical_success": "The manager is very embarrassed, deletes everything and gives you a generous voucher.",
            "success": "An apology and a clean slate.",
            "mild_success": "They promise to delete most of it.",
            "mild_failure": "The assistant asks you to repeat what needs deleting.",
            "failure": "The desk microphone is on.",
            "critical_failure": "They now have two confessions and a new offer on each.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Shop somewhere else",
            "description": "A market stall never remembers.",
            "critical_success": "The greengrocer is lovely, cheap and hard of hearing. You leave with free plums.",
            "success": "A nice little shop with no screens.",
            "mild_success": "Further to walk, but peaceful.",
            "mild_failure": "It costs more and shuts early.",
            "failure": "The offers follow you by post.",
            "critical_failure": "The new shop has the very same till, and it says 'hello again'.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"mild_failure": "-XS"},
        },
    ],
}
