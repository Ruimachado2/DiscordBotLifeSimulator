# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_whispering_drain [supernatural/after_super_whispering_drain.py]: call_a_plumber on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_whispering_drain, when "call_a_plumber" went badly.

EVENT = {
    "id": "then_super_whispering_drain",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_whispering_drain",
        "option": "call_a_plumber",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Drain's Representative",
    "description": "**Calling in a plumber did nothing to mend things with the drain.** It now feels you've escalated matters, and a small damp man with a briefcase says he is representing it.",
    "options": [
        {
            "label": "Negotiate terms",
            "description": "Over a cup of tea",
            "critical_success": "You settle it handsomely: the drain drops everything and he pays you for your time, in wet but real notes.",
            "success": "A fair deal. No more grease, no more gurgling.",
            "mild_success": "You agree to apologise on alternate days.",
            "mild_failure": "He keeps asking for a biscuit clause.",
            "failure": "The talks fail because of teabags.",
            "critical_failure": "You sign without reading and now owe the drain a bill.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Get your own sink expert",
            "description": "One expert against another",
            "critical_success": "Your expert is so formidable that the damp man flees, leaving his briefcase and a silent house.",
            "success": "They have a firm talk. The pipes settle down.",
            "mild_success": "Neither side wins.",
            "mild_failure": "Your expert takes the drain's side too.",
            "failure": "They both charge by the gurgle.",
            "critical_failure": "They go into business together and your kitchen is the office.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
        },
        {
            "label": "Scrub every plughole",
            "description": "Actions, not words",
            "critical_success": "Your plugholes gleam so brightly that the drain is overcome, and the case is withdrawn with compliments.",
            "success": "A clean sweep. The grumbling stops.",
            "mild_success": "The bath is pleased. The sink wants more.",
            "mild_failure": "You find something in the pipe and wish you hadn't.",
            "failure": "You're accused of tampering with evidence.",
            "critical_failure": "A geyser of old suds hits the ceiling.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
