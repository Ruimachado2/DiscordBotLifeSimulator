# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_haunted_treadmill [fitness/haunted_treadmill.py]: hold_a_s_ance_on_it on a win (in 2 to 8 days)
# May book:
#   then_fitness_haunted_treadmill [fitness/then_fitness_haunted_treadmill.py]: follow_the_ghost_s_plan on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_haunted_treadmill, when "hold_a_s_ance_on_it" went well.

EVENT = {
    "id": "after_fitness_haunted_treadmill",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_haunted_treadmill",
        "option": "hold_a_s_ance_on_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Coach From Beyond",
    "description": "Your **séance on the treadmill** got an answer. Now the display at the leisure centre shows your name, followed by the words SAME TIME TUESDAY? I HAVE A PLAN.",
    "options": [
        {
            "label": "Follow the ghost's plan",
            "description": "A coach is a coach.",
            "critical_success": "Six weeks of progress in one. The display shows a little trophy and your name.",
            "success": "The plan is tough and fair. You feel stronger already.",
            "mild_success": "You do most of it. The ghost flashes a polite SIGH.",
            "mild_failure": "The plan is mostly lunges. You walk like a crab.",
            "failure": "The treadmill speeds up whenever you complain.",
            "critical_failure": "The ghost forgets you need breathing and you are carried off to the café.",
            "effects": {"fitness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Ask about the afterlife",
            "description": "Make conversation.",
            "critical_success": "The ghost spells out three things about life so wise that you write them on your hand.",
            "success": "You have a slow, lovely chat, one letter at a time.",
            "mild_success": "The ghost mostly wants to talk about trainers.",
            "mild_failure": "Each answer is just a heart rate.",
            "failure": "The ghost takes offence and shows you a very unflattering step count.",
            "critical_failure": "The display types for four hours and the centre locks up with you in it.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Politely decline",
            "description": "Tuesdays are busy.",
            "critical_success": "The ghost shows NO WORRIES and wishes you well. A fine parting.",
            "success": "It accepts, and dims its lights kindly.",
            "mild_success": "It accepts, but shows MAYBE WEDNESDAY?",
            "mild_failure": "Your own phone starts counting down to Tuesday.",
            "failure": "Every screen at the centre now says PLEASE.",
            "critical_failure": "You hear a treadmill humming outside your window on Tuesday night.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
