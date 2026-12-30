# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_icicle_of_doom [freak_accidents/icicle_of_doom.py]: go_out_the_back_door on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_icicle_of_doom, when "go_out_the_back_door" went badly.

EVENT = {
    "id": "after_freak_icicle_of_doom",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_icicle_of_doom",
        "option": "go_out_the_back_door",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Icicle Has Family",
    "description": "Going **out the back** to dodge that icicle went wrong. It seems icicles talk to each other. This morning there's a row of small ones over the back door and a big one over the front, and they look organised.",
    "options": [
        {
            "label": "Knock them down",
            "description": "With a broom and a saucepan hat.",
            "critical_success": "You clear the lot like a knight, and a neighbour pays you to do theirs.",
            "success": "Down they come, one tinkle after another.",
            "mild_success": "You get the little ones. The big one can wait.",
            "mild_failure": "The broom snaps.",
            "failure": "One goes down your collar.",
            "critical_failure": "The gutter comes down with them and the repair is not cheap.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-M"},
        },
        {
            "label": "Fix the gutter",
            "description": "Deal with the root of it.",
            "critical_success": "A perfect repair. No more drips, ever, and you find a lost coin stash in the gutter.",
            "success": "The leak stops and so does the ambush.",
            "mild_success": "It's patched with tape, but it holds.",
            "mild_failure": "You patch the wrong bit.",
            "failure": "You drop your tools and have to go and get them, past the icicles.",
            "critical_failure": "You pull the whole gutter off and owe a builder.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Use a window",
            "description": "Nobody expects the window.",
            "critical_success": "You step out elegantly, and the icicles are left looking foolish. The fresh air does you good.",
            "success": "A simple hop and you're away.",
            "mild_success": "You get out, minus one button.",
            "mild_failure": "You're stuck halfway with your legs waving.",
            "failure": "You land in the frozen water butt.",
            "critical_failure": "You go through the cold frame and it's someone's seedlings, which you replace.",
            "effects": {"health": "+S", "happiness": "+XS"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
