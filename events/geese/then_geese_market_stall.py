# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_geese_market_stall [geese/after_geese_market_stall.py]: say_you_ve_never_seen_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_geese_market_stall, when "say_you_ve_never_seen_it" went well.

EVENT = {
    "id": "then_geese_market_stall",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_geese_market_stall",
        "option": "say_you_ve_never_seen_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Heavy Coin",
    "description": "You told the man you'd **never seen his coin**, and off he went. It's still with you. Lately it has felt heavier than a coin should, and in your pocket it always lies heads up.",
    "options": [
        {
            "label": "Take it back to him",
            "description": "Own up at last.",
            "critical_success": "He's so touched that you came that he tells you to keep it, and gives you a second reward for honesty.",
            "success": "He takes it kindly and you walk home feeling happy.",
            "mild_success": "He takes it, with a look that says he knew.",
            "mild_failure": "You can't find him, and the coin seems pleased.",
            "failure": "He accuses you of swapping it.",
            "critical_failure": "He calls the whole street out to hear you admit that you lied.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Spend it on something nice",
            "description": "A coin is a coin.",
            "critical_success": "The shopkeeper spots a rare one, and pays you handsomely over the odds.",
            "success": "It buys a very good bun.",
            "mild_success": "It buys a bun, though they check it twice.",
            "mild_failure": "It's foreign. Nobody will take it.",
            "failure": "It turns up in your change the same afternoon.",
            "critical_failure": "A goose at the counter recognises it and makes a great deal of noise.",
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_failure": {"geese": "-2"}},
        },
        {
            "label": "Drop it in the wishing well",
            "description": "Let the well decide.",
            "critical_success": "You wish for peace of mind and get it, along with a banknote blowing past your feet.",
            "success": "Plop. You feel enormously better.",
            "mild_success": "It takes two throws.",
            "mild_failure": "The well is dry and everyone hears it clang.",
            "failure": "You throw your front door key with it.",
            "critical_failure": "The coin is back on your pillow by morning, wet.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
