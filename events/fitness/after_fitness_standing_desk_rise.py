# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_standing_desk_rise [fitness/standing_desk_rise.py]: try_to_make_it_stop_rising on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_standing_desk_rise, when "try_to_make_it_stop_rising" went badly.

EVENT = {
    "id": "after_fitness_standing_desk_rise",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_standing_desk_rise",
        "option": "try_to_make_it_stop_rising",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Desk Has Sent a Card",
    "description": "You tried to **stop the standing desk** and it only went higher. A card has now reached you at home, typed: 'Hello. I have risen. I am lonely up here.'",
    "options": [
        {
            "label": "Go and talk it down",
            "key": "go_and_coax_it_down",
            "description": "Speak softly to the furniture.",
            "critical_success": "It sinks gently at the sound of your voice, and the grateful staff press a reward on you.",
            "success": "A few kind words and it comes down.",
            "mild_success": "It comes halfway, which is a start.",
            "mild_failure": "It hums and ignores you.",
            "failure": "You climb up after it and need the ladder.",
            "critical_failure": "It lowers fast, onto your foot.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send a manual",
            "description": "It should read about itself.",
            "critical_success": "The desk follows page nine exactly, and the company that made it pays you for finding a fault.",
            "success": "It reads it and settles at a sensible height.",
            "mild_success": "It only reads the French.",
            "mild_failure": "It returns the manual, unopened.",
            "failure": "It learns about the turbo setting.",
            "critical_failure": "It goes through the ceiling, and your name's on the envelope.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write back",
            "description": "Everyone needs a pen friend.",
            "critical_success": "A charming correspondence begins, and you've never felt so understood.",
            "success": "Its replies are short, warm and typed.",
            "mild_success": "It only writes about heights.",
            "mild_failure": "It wants a letter daily.",
            "failure": "It reads your letter aloud to the whole floor.",
            "critical_failure": "It invites itself to stay, and the delivery charge is yours.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
