# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_theme_tune [internet_fame/after_net_theme_tune.py]: do_your_own_stunts on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_theme_tune, when "do_your_own_stunts" went badly.

EVENT = {
    "id": "then_net_theme_tune",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_theme_tune",
        "option": "do_your_own_stunts",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Stunt School",
    "description": "Doing your own stunts went rather wrong. A retired clown has seen the footage and is offering you **lessons in falling over properly**.",
    "options": [
        {
            "label": "Take the lessons",
            "description": "Learn the ancient art",
            "critical_success": "You fall like a feather, bounce straight back up and are fitter and happier than you've been in years.",
            "success": "You learn to land on your bottom with style.",
            "mild_success": "You master one fall out of five.",
            "mild_failure": "You fall well, but never when asked.",
            "failure": "You pull something important.",
            "critical_failure": "You break his practice table and owe him a new one.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask for a stunt double",
            "description": "Somebody else can suffer",
            "critical_success": "The double is brilliant, the episode is a big success and your share of the money is very nice.",
            "success": "A splendid show and not a bruise on you.",
            "mild_success": "The double looks nothing like you, but nobody minds much.",
            "mild_failure": "The double wants your lines too.",
            "failure": "The double trips over you.",
            "critical_failure": "The double sends you a bill for his trousers.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Just walk about normally",
            "description": "Let the pavement do the work",
            "critical_success": "Your walk is so ordinary and soothing that viewers call it the finest thing on screen.",
            "success": "A gentle episode, with a nice bit by the postbox.",
            "mild_success": "Quiet, and mostly watchable.",
            "mild_failure": "Nothing happens for so long that the person filming falls asleep.",
            "failure": "You trip for real, and it's not even funny.",
            "critical_failure": "You walk into the person filming, and the camera breaks.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
