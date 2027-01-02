# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_mystery_unboxing [internet_fame/after_net_mystery_unboxing.py]: hum_back_at_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_mystery_unboxing, when "hum_back_at_it" went badly.

EVENT = {
    "id": "then_net_mystery_unboxing",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_mystery_unboxing",
        "option": "hum_back_at_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Humming Spreads",
    "description": "Humming back only encouraged it, and now there is **more humming than before**. Somebody from the post office is at the door wearing ear muffs.",
    "options": [
        {
            "label": "Sing over it",
            "description": "Loud and cheerful",
            "critical_success": "You find the one song it can't follow, and the hum gives up for good. The postal worker gives you a voucher.",
            "success": "A loud, happy chorus, and then lovely quiet.",
            "mild_success": "It stops for a bit, to think.",
            "mild_failure": "It learns the words.",
            "failure": "It joins in, much higher than you.",
            "critical_failure": "The whole street can hear you, and they are all cross.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Hand it over",
            "description": "Let the experts have it",
            "critical_success": "They take away every last hum, say sorry very nicely and pay you for the trouble.",
            "success": "It goes off in a padded sack, and you sleep.",
            "mild_success": "Most of it goes. A little stays in the teapot.",
            "mild_failure": "The sack is too small.",
            "failure": "They leave you a form and the hum.",
            "critical_failure": "The sack splits and you're charged for it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sleep in ear plugs",
            "description": "Wait it out",
            "critical_success": "You sleep for twelve blissful hours, and when you wake it has gone.",
            "success": "A proper rest at last.",
            "mild_success": "You doze, more or less.",
            "mild_failure": "You can hear it through your teeth.",
            "failure": "One ear plug goes missing inside your ear.",
            "critical_failure": "You miss your alarm, the door and most of the day.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
