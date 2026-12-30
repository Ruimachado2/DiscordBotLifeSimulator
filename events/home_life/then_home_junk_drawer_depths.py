# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_home_junk_drawer_depths [home_life/after_home_junk_drawer_depths.py]: manage_without_the_key on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_home_junk_drawer_depths, when "manage_without_the_key" went badly.

EVENT = {
    "id": "then_home_junk_drawer_depths",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_home_junk_drawer_depths",
        "option": "manage_without_the_key",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Still Keyless",
    "description": "Managing without the spare key did not go smoothly. Today you have decided that **something must be done about keys** once and for all.",
    "options": [
        {
            "label": "Get a spare cut",
            "description": "Visit the man at the stall",
            "critical_success": "The key fits perfectly, and he throws in a smart key ring and a tip that saves you a fortune on a new lock.",
            "success": "A shiny new key that works first time.",
            "mild_success": "The key works if you jiggle it.",
            "mild_failure": "He cuts a lovely key to somewhere else.",
            "failure": "The key snaps off in the lock.",
            "critical_failure": "The key snaps, the locksmith comes and the drawer somehow hears about it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Hang a hook by the door",
            "description": "A home for every key",
            "critical_success": "Your hook is so handsome and useful that you never lose anything again, and you feel unstoppable.",
            "success": "The key goes on the hook. Simple and brilliant.",
            "mild_success": "You use the hook most days.",
            "mild_failure": "The hook falls off with a chunk of plaster.",
            "failure": "You hang everything there except keys.",
            "critical_failure": "The whole shelf of hooks crashes down and breaks a vase.",
            "effects": {"stress": "-S", "intelligence": "+XS", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Trust a neighbour with one",
            "description": "Leave it next door",
            "critical_success": "They're so pleased to be trusted that they water your plants whenever you're out, too.",
            "success": "They put it somewhere safe and you sleep easy.",
            "mild_success": "They take it, and tell you their own lock troubles.",
            "mild_failure": "They keep it in their own junk drawer.",
            "failure": "They forget which key is yours.",
            "critical_failure": "They let themselves in to check it works, while you're in the bath.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
}
