# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_vicar_doubts [townsfolk/vicar_llamas.py]: say_follow_your_heart on a win (in 8 to 20 days)
# --- End of story links ---

# The old vicar, in a scarf.

EVENT = {
    "id": "town_tansley_scarf",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "town_vicar_doubts",
        "option": "say_follow_your_heart",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "conditions": {"flags": ["new_vicar"]},
    "title": "Brother Tansley",
    "description": "**Brother Tansley**, who used to be your vicar, is at your door in four scarves. Further back stands Reverend Okafor with a clipboard. Both want you to say whose side you're on.",
    "options": [
        {
            "label": "Stand with the scarves",
            "description": "Warm.",
            "critical_success": "You're given a scarf of such warmth that you never feel a draught again, or so it seems.",
            "success": "A good scarf and a grateful hug.",
            "mild_success": "A small scarf.",
            "mild_failure": "A scarf that itches.",
            "failure": "Okafor writes your name down.",
            "critical_failure": "You're wound into all four scarves and left.",
            "sets": {"rep": {"cult": "+1"}},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Stand with the clipboard",
            "description": "Organised.",
            "critical_success": "The new vicar finds you a paid job ringing one bell once a week.",
            "success": "Okafor nods and remembers.",
            "mild_success": "A tick by your name.",
            "mild_failure": "The tick goes in the wrong column.",
            "failure": "Tansley looks at you like a kicked llama.",
            "critical_failure": "You're put down for the sponsored silence.",
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Make them both tea",
            "description": "Keep the peace.",
            "critical_success": "By the second pot they're planning a joint fete, with you in charge of the takings.",
            "success": "They part friends.",
            "mild_success": "They part.",
            "mild_failure": "They argue about the tea.",
            "failure": "They agree about one thing: you.",
            "critical_failure": "The pot goes over all four scarves.",
            "conduct": "kind",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
