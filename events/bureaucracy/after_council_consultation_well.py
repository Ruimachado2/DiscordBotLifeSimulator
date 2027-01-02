# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_consultation [bureaucracy/council_consultation.py]: tick_gravel on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_consultation, when "tick_gravel" went well.

EVENT = {
    "id": "after_council_consultation_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_consultation",
        "option": "tick_gravel",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Reliable Resident",
    "description": "Ticking 'gravel' so quickly means the town hall now thinks you are the perfect person to ask. An invitation arrives to join a group that decides things.",
    "options": [
        {
            "label": "Take your seat",
            "description": "There's free squash",
            "critical_success": "You settle three matters before the squash is poured. They press an attendance fee on you.",
            "success": "Brisk, sensible decisions. You're home by eight.",
            "mild_success": "You agree to most things and only one is odd.",
            "mild_failure": "You find yourself on a sub-panel about the panel.",
            "failure": "You nod off and wake up as treasurer.",
            "critical_failure": "You tick the wrong box and approve a giant leek for your own front garden.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"council": "+1"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Stand up for gravel",
            "description": "It's your signature issue",
            "critical_success": "Your gravel speech is so stirring that people weep. A quarry sends you a thank-you hamper.",
            "success": "The panel agrees there's a lot to be said for gravel.",
            "mild_success": "Gravel is noted, along with your enthusiasm.",
            "mild_failure": "A teapot supporter brings slides.",
            "failure": "You're asked to define gravel and can't.",
            "critical_failure": "You scatter a sample and someone skates the length of the chamber.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send your apologies",
            "description": "Gravel people stay home",
            "critical_success": "Your one-line apology is so tasteful that they make it policy. You have a lovely evening in.",
            "success": "A quiet night. Nobody minds.",
            "mild_success": "They send the minutes. All sixty pages.",
            "mild_failure": "They assume you agree with everything.",
            "failure": "They hold the meeting on your step.",
            "critical_failure": "In your absence you're voted chair of drains.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
