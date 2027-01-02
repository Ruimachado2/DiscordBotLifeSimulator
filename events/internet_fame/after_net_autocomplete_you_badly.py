# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_autocomplete_you [internet_fame/autocomplete_you.py]: never_search_your_name_again on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_autocomplete_you, when "never_search_your_name_again" went badly.

EVENT = {
    "id": "after_net_autocomplete_you_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_autocomplete_you",
        "option": "never_search_your_name_again",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Ask the Search Bar",
    "description": "You swore to **never search your name** again, but the rest of the world carried on. Today a stranger stops you to ask, quite politely, about your left shoe.",
    "options": [
        {
            "label": "Show them the shoe",
            "description": "Give the people what they want",
            "critical_success": "The shoe is so ordinary that the mystery ends at once. The stranger buys you lunch to mark the end of it.",
            "success": "They take a good look, thank you and seem at peace. Word gets round that there's nothing to see.",
            "mild_success": "They're satisfied, but ask after the right one.",
            "mild_failure": "They photograph it from nine angles while you stand on one leg.",
            "failure": "They say it isn't the real shoe and that you've swapped it.",
            "critical_failure": "They run off with it. You hop home and buy another pair.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Invent a grand story",
            "description": "The shoe has a past",
            "critical_success": "Your tale of the shoe and a lighthouse is so good a museum asks to hear it again, for a fee.",
            "success": "They're spellbound, and tip you for the trouble of telling it.",
            "mild_success": "They half believe it. So do you, a bit.",
            "mild_failure": "They check your facts on the spot and raise an eyebrow.",
            "failure": "Your story contradicts itself in the second sentence, and they've recorded it.",
            "critical_failure": "The story goes round the world with you as the villain of it.",
            "effects": {"intelligence": "+XS", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S", "success": "+XS"},
        },
        {
            "label": "Ask them to stop",
            "description": "Just say how it feels",
            "critical_success": "They are very embarrassed, and start a campaign to leave you alone. It works beautifully.",
            "success": "They apologise sincerely and tell their friends to leave you alone.",
            "mild_success": "They agree, then ask one last tiny question.",
            "mild_failure": "They nod and post about how touchy you are.",
            "failure": "'Exactly what a person who isn't real would say,' they whisper.",
            "critical_failure": "Your plea is filmed and set to sad music. Now it's under your name too.",
            "effects": {"stress": "-M", "social": "+XS"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "honest",
            "critical_failure_effects": {"happiness": -30},
        },
    ],
}
