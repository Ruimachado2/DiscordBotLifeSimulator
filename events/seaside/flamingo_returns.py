# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_flamingo [seaside/flamingo.py]: leave_it_in_the_shop on a loss (in 4 to 12 days); sail_it_out_to_sea on high failure (in 4 to 12 days)
# --- End of story links ---

# Back Three Times

EVENT = {
    "id": "sea_flamingo_returns",
    "title": "Back Three Times",
    "after": [
        {
            "event": "sea_flamingo",
            "option": "sail_it_out_to_sea",
            "outcome": "failure",
            "in_days": [4, 12],
        },
        {
            "event": "sea_flamingo",
            "option": "leave_it_in_the_shop",
            "outcome": "loss",
            "in_days": [4, 12],
        },
    ],
    "once": True,
    "description": "The gigantic inflatable flamingo is in your way. It is nowhere near the sea, it has no explanation and it is still a little damp. That makes three times it has come back.",
    "options": [
        {
            "label": "Take it back to the shop",
            "description": "Again.",
            "critical_success": "The shopkeeper pays you handsomely to say nothing and locks it in the back.",
            "success": "He sighs, takes it in and gives you a stick of rock.",
            "mild_success": "He takes it, with conditions.",
            "mild_failure": "The shop is shut and the flamingo knows it.",
            "failure": "He makes you pay for bringing it back.",
            "critical_failure": "You take it back. It beats you home.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Make friends with it",
            "description": "It clearly wants something.",
            "critical_success": "It makes a superb armchair and you have the best evening in weeks.",
            "success": "You sit on it together, so to speak, and all is calm.",
            "mild_success": "It seems satisfied with a corner.",
            "mild_failure": "It takes up more room than you have.",
            "failure": "It squeaks all night.",
            "critical_failure": "It deflates on you, slowly, at length.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Let the air out",
            "description": "Be firm.",
            "critical_success": "It folds down to the size of a sandwich and stays there. You are very proud.",
            "success": "A long hiss, and peace.",
            "mild_success": "Most of the air goes. The head stays up.",
            "mild_failure": "You cannot find the valve.",
            "failure": "It blows you across the room.",
            "critical_failure": "It is flat by teatime and fat again by breakfast.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-XS"},
        },
    ],
}
