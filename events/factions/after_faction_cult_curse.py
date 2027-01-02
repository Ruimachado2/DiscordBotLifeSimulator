# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_cult_curse [factions/cult_curse.py]: embrace_the_curse on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows faction_cult_curse, when "embrace_the_curse" went badly.

EVENT = {
    "id": "after_faction_cult_curse",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_cult_curse",
        "option": "embrace_the_curse",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Curse Has Spread",
    "description": "**Embracing the llama curse** only encouraged it. Today it has reached your post: every letter you open begins 'Dear Llama', and a polite man from the cult is waiting on the step to ask how you're getting on.",
    "options": [
        {
            "label": "Ask him to lift it",
            "description": "Politely. Very politely.",
            "critical_success": "He's so touched by your manners that he lifts it at once and leaves a basket of jam.",
            "success": "He waves a leaflet over you, and the post goes back to normal.",
            "mild_success": "He lifts most of it. You're still 'Llama' to the gas company.",
            "mild_failure": "He has to ask his supervisor, who's on holiday.",
            "failure": "He mishears and tops it up.",
            "critical_failure": "He invites the whole chapter round to discuss it, and they eat all your food.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"cult": "+2"},
                "success": {"cult": "+1"},
                "mild_success": {"cult": "+1"},
            },
        },
        {
            "label": "Make a tiny offering",
            "description": "Humble. Really humble.",
            "critical_success": "Your single crumb is judged perfectly humble, and your luck turns round completely.",
            "success": "The offering is accepted and your toast lands the right way up.",
            "mild_success": "Accepted, with a note about your attitude.",
            "mild_failure": "It's slightly too grand, and they're hurt.",
            "failure": "The wind takes it before he sees it.",
            "critical_failure": "It's far too grand: you're cursed in English and in llama.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"cult": "+2"},
                "success": {"cult": "+1"},
                "mild_failure": {"cult": "-1"},
                "critical_failure": {"cult": "-1"},
            },
        },
        {
            "label": "Sign your letters 'Llama'",
            "description": "If you can't beat them, join them.",
            "critical_success": "You're so convincing that the gas company sends Llama a refund.",
            "success": "It saves a lot of arguing, and you find it oddly restful.",
            "mild_success": "It works, apart from at the bank.",
            "mild_failure": "Your friends start doing it too.",
            "failure": "Your signature is rejected everywhere.",
            "critical_failure": "A real llama's debts are sent to you, and you pay them to make it stop.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
