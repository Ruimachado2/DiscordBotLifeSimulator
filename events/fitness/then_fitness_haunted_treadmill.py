# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_fitness_haunted_treadmill [fitness/after_fitness_haunted_treadmill.py]: follow_the_ghost_s_plan on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_fitness_haunted_treadmill, when "follow_the_ghost_s_plan" went badly.

EVENT = {
    "id": "then_fitness_haunted_treadmill",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_fitness_haunted_treadmill",
        "option": "follow_the_ghost_s_plan",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Ghost's Apology",
    "description": "**The ghost's training plan** went badly wrong, and it seems to know. The treadmill display is scrolling SORRY, very slowly. Underneath it says: SECOND PLAN? GENTLER. PROMISE.",
    "options": [
        {
            "label": "Give the gentle plan a go",
            "description": "Everyone deserves a second chance.",
            "critical_success": "It is perfectly judged. You finish glowing and the display draws you a tiny heart.",
            "success": "Slow, steady and kind. You feel much better for it.",
            "mild_success": "It's gentle until the last five minutes, when the ghost goes back to its old ways.",
            "mild_failure": "Gentle, to a ghost, still involves a hill.",
            "failure": "The ghost gets excited and the speed creeps up and up.",
            "critical_failure": "The treadmill takes off at full speed and fires you into a rack of foam rollers.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Write it a better plan",
            "description": "Teach the coach how to coach.",
            "critical_success": "The ghost is thrilled. It now runs the best over-sixties class in town, using your plan.",
            "success": "It reads every line and follows it to the letter.",
            "mild_success": "It follows most of it, but will not give up lunges.",
            "mild_failure": "It corrects your plan, mostly by adding lunges.",
            "failure": "It takes offence and displays your weight in large figures.",
            "critical_failure": "The display locks on your plan's one spelling mistake and the whole gym reads it.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Switch it off at the wall",
            "description": "Some friendships need a plug.",
            "critical_success": "The screen fades with a small THANKS ANYWAY. You feel light and free, and sleep beautifully.",
            "success": "It goes dark. A quiet session on the bike follows.",
            "mild_success": "It goes dark, mostly. A faint OK lingers.",
            "mild_failure": "It stays on. It does not run on electricity.",
            "failure": "Every machine in the room lights up to ask why.",
            "critical_failure": "You pull the wrong plug and stop the whole aqua class's music. They are not pleased.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
