# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_name_the_gritter [bureaucracy/after_council_name_the_gritter.py]: disband_with_honour on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_name_the_gritter, when "disband_with_honour" went badly.

EVENT = {
    "id": "then_council_name_the_gritter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_name_the_gritter",
        "option": "disband_with_honour",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "First Frost",
    "description": "When you **said goodbye to the Gritty McGritface campaign**, not everyone was happy. The first hard frost has come, and some old supporters are standing by the road with posters, waiting for you to say the name.",
    "options": [
        {
            "label": "Say the name",
            "description": "Once, loud, as the gritter passes.",
            "critical_success": "The driver hears, honks twice and grins. From then on the whole town says it. You won after all.",
            "success": "Your supporters cheer. All is forgiven on the kerb.",
            "mild_success": "You say it a moment after it's gone by. It still counts.",
            "mild_failure": "Your voice breaks on the 'Mc'.",
            "failure": "The gritter passes and fills your shoes.",
            "critical_failure": "You slip as you shout and slide all the way to the depot gates.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"social": 1},
        },
        {
            "label": "Bring out flasks",
            "description": "Thaw them first, argue later.",
            "critical_success": "Over hot chocolate they decide the real campaign was the friends they made, and give you a woolly hat.",
            "success": "Everyone warms up and goes home happy.",
            "mild_success": "They drink it, still holding the posters.",
            "mild_failure": "It's gone cold by the time it's poured.",
            "failure": "They want marshmallows and are firm about it.",
            "critical_failure": "The flask lid freezes on and they take it as a sign.",
            "effects": {"social": "+S", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Grit the pavement yourself",
            "description": "Actions, not names.",
            "critical_success": "You grit the whole street before breakfast. Neighbours and supporters salute you as the true McGritface.",
            "success": "Nobody slips. Quiet respect all round.",
            "mild_success": "You run out halfway and it's still a kindness.",
            "mild_failure": "You grit your own feet.",
            "failure": "You use sugar by mistake.",
            "critical_failure": "The bag splits and you have to clear it all up.",
            "effects": {"fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "standing": {"critical_success": {"neighbours": "+2"}, "success": {"neighbours": "+1"}},
        },
    ],
}
