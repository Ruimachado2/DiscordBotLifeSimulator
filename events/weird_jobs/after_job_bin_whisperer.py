# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_bin_whisperer [weird_jobs/bin_whisperer.py]: just_empty_them on a loss (in 2 to 8 days)
# May book:
#   then_job_bin_whisperer [weird_jobs/then_job_bin_whisperer.py]: give_them_a_good_wash on a win (in 2 to 8 days)
# --- End of story links ---

# Follows job_bin_whisperer, when "just_empty_them" went badly.

EVENT = {
    "id": "after_job_bin_whisperer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_bin_whisperer",
        "option": "just_empty_them",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Bins Want a Word",
    "description": "**You tried to just empty the Elm Road bins without asking how they felt, and they were deeply offended.** This morning three of them are standing outside your home with their lids shut.",
    "options": [
        {
            "label": "Listen to all three",
            "description": "The whole story this time.",
            "critical_success": "They pour their hearts out and leave as friends. The council sends a small bonus for the recovery.",
            "success": "A long chat, a little weeping and they trundle home.",
            "mild_success": "Two are satisfied. The third wants it in writing.",
            "mild_failure": "The recycling one talks about tins until dark.",
            "failure": "They say you're only listening because they're outside.",
            "critical_failure": "Seven more arrive, having heard you're doing sessions.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Give them a good wash",
            "description": "Everyone likes to feel fresh.",
            "critical_success": "They sparkle so brightly that they forgive everything and sing you a little tune.",
            "success": "Clean bins, happy bins.",
            "mild_success": "They enjoy it, apart from the hose up the middle.",
            "mild_failure": "The smell transfers to you.",
            "failure": "One shakes itself dry all over you.",
            "critical_failure": "Your soapy water floods the pavement and the neighbours come out to watch you slip.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Stay indoors till they go",
            "description": "Bins can't ring bells.",
            "critical_success": "They get bored by lunch and leave a perfectly folded bag by way of peace.",
            "success": "They drift off when the lorry comes.",
            "mild_success": "They leave, apart from the little caddy.",
            "mild_failure": "You can't get out to the shop.",
            "failure": "One rings the bell. So they can.",
            "critical_failure": "They camp out, and the whole street asks what you did.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
