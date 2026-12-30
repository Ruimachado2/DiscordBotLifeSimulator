# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_pickling_phase [food_disasters/pickling_phase.py]: sell_them_at_a_market_stall on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_pickling_phase, when "sell_them_at_a_market_stall" went badly.

EVENT = {
    "id": "after_food_pickling_phase_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_pickling_phase",
        "option": "sell_them_at_a_market_stall",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Glowing Jar",
    "description": "Your pickle stall was a flop, and you've been avoiding the leftovers. Tonight one jar at the back of the cupboard is **giving off a soft green light**, bright enough to read by.",
    "options": [
        {
            "label": "Show it to the museum",
            "description": "Surely somebody wants this.",
            "critical_success": "The museum is enchanted, pays handsomely and puts your name on a brass plate.",
            "success": "They take it as a curiosity and give you a small fee.",
            "mild_success": "They'll have it on loan. No money, one nice label.",
            "mild_failure": "The curator says they already have a glowing egg.",
            "failure": "The jar goes out on the bus and everyone stares.",
            "critical_failure": "It bursts in the foyer and you pay for the carpet.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Use it as a night light",
            "description": "Waste not, want not.",
            "critical_success": "The loveliest glow you've ever slept beside. You've never felt so rested.",
            "success": "Handy, pretty and free.",
            "mild_success": "It works, though it gurgles.",
            "mild_failure": "The light keeps you up.",
            "failure": "It dims and brightens in time with your breathing, which is a lot.",
            "critical_failure": "It pops at 3am and the bedroom smells of vinegar for a week.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
        },
        {
            "label": "Taste it",
            "description": "One small, brave crunch.",
            "critical_success": "Extraordinary. You feel you could run up a church spire, and you half do.",
            "success": "Zingy, crisp and strangely good for you.",
            "mild_success": "It tastes of green. You're fine.",
            "mild_failure": "Your tongue glows until the weekend.",
            "failure": "You spend a long night regretting your choices.",
            "critical_failure": "You're ill for days, and your insides are visible through your vest.",
            "effects": {"health": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-M"},
            "checks": {"health": 1},
        },
    ],
}
