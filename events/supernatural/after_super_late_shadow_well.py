# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_late_shadow [supernatural/late_shadow.py]: ask_it_politely_to_be_on_time on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_late_shadow, when "ask_it_politely_to_be_on_time" went well.

EVENT = {
    "id": "after_super_late_shadow_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_late_shadow",
        "option": "ask_it_politely_to_be_on_time",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Day Off for Your Shadow",
    "description": "Ever since you asked nicely, your shadow has made a real effort with its timekeeping. Now it's standing by the door, **holding what is clearly a request for a day off**.\n\nYou can't read it, but it has drawn a little deckchair.",
    "options": [
        {
            "label": "Say yes",
            "description": "It's earned it.",
            "critical_success": "It comes back rested, tall and sharp, and you have a spring in your step for weeks.",
            "success": "It has a lovely day, and you cope without it.",
            "mild_success": "It takes the day, and half the next.",
            "mild_failure": "You feel oddly thin all day and keep checking behind you.",
            "failure": "People notice you haven't got one, and have questions.",
            "critical_failure": "It sends a shadow postcard and shows no sign of returning until it's good and ready.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Go with it",
            "description": "A day off for both of you.",
            "critical_success": "You spend a perfect day side by side in two deckchairs, both entirely on time for nothing.",
            "success": "A restful day out. Your shadow even fetches, in its way.",
            "mild_success": "Pleasant enough, though it takes the shady spot.",
            "mild_failure": "It rains, and it goes home.",
            "failure": "You fall asleep and wake up burnt in the shape of everywhere it wasn't.",
            "critical_failure": "It disappears into a bigger shadow and you wait till dusk to get it back.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
        },
        {
            "label": "Not this week",
            "description": "You've a lot on.",
            "critical_success": "It takes it so well that it offers to do the washing up, or at least the shadow of it, and you feel very organised.",
            "success": "It nods and stays at its post.",
            "mild_success": "It stays, with a slight slouch.",
            "mild_failure": "It starts turning up late again, so that you notice.",
            "failure": "It does only the very least it has to, copying only your worst postures.",
            "critical_failure": "It walks out, and returns three days later with a different hat.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
        },
    ],
}
