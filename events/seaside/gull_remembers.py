# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_gull_grievance [seaside/gull_grievance.py]: chase on a loss (in 3 days)
# --- End of story links ---

# The Gull Remembers

EVENT = {
    "id": "sea_gull_remembers",
    "title": "The Gull Remembers",
    "after": {"event": "sea_gull_grievance", "option": "chase", "outcome": "loss", "in_days": 3},
    "description": (
        "You are a long way from the seaside. There is a gull on your windowsill. It has a chip paper "
        "in its beak and it places it, very deliberately, where you can see it."
    ),
    "options": [
        {
            "label": "Apologise properly",
            "conduct": "kind",
            "description": "With chips. Salt and vinegar.",
            "critical_success": "The feud ends. Now and then something shiny appears on your sill, including real money.",
            "success": "It accepts, eats and leaves. You feel forgiven.",
            "mild_success": "It takes the chips but leaves the paper, as a reminder.",
            "mild_failure": "It eats the chips and stays for more.",
            "failure": "It is too late for that. It screams at the window until the street complains.",
            "critical_failure": "It gets in. It gets into everything, and breaks most of it.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stare it down",
            "description": "First to blink loses.",
            "critical_success": "The gull blinks, bows its head and never troubles you again. You feel about nine feet tall.",
            "success": "After an hour it leaves. You win.",
            "mild_success": "You both blink at once and agree to call it a draw.",
            "mild_failure": "You blink. It seems satisfied with that.",
            "failure": "It is still there at bedtime. It is there at breakfast.",
            "critical_failure": "You now check every windowsill, rooftop and hat for that gull.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["mood_smug"]},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Draw the curtains",
            "description": "No gull, no problem.",
            "critical_success": "You have a long, dim, lovely nap and the gull gets bored and goes to bother the neighbours.",
            "success": "Eventually it gives up.",
            "mild_success": "It taps for a while, then less.",
            "mild_failure": "You can see its shadow. It can see that you can.",
            "failure": "The tapping goes on all night.",
            "critical_failure": "It learns the doorbell.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
    ],
}
