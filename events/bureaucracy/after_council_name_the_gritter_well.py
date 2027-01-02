# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_name_the_gritter [bureaucracy/council_name_the_gritter.py]: campaign_for_gritty_mcgritface on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_name_the_gritter, when "campaign_for_gritty_mcgritface" went well.

EVENT = {
    "id": "after_council_name_the_gritter_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_name_the_gritter",
        "option": "campaign_for_gritty_mcgritface",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The First Frost",
    "description": "It's the first frost, and the gritter you campaigned about is idling outside. The driver leans out: **'You're the reason for all this. Fancy a ride?'**",
    "options": [
        {
            "label": "Climb aboard",
            "description": "Orange lights and a flask",
            "critical_success": "You grit the whole town like royalty, waved at from every window. The driver calls you a natural.",
            "success": "A warm, rumbling, wonderful morning.",
            "mild_success": "Lovely, apart from the smell of damp glove.",
            "mild_failure": "You pull the wrong lever and grit a bus stop quite thoroughly.",
            "failure": "You feel sick in the cab all the way down the hill.",
            "critical_failure": "You grit the inside of the mayor's open car, and there's a bill.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Offer to shovel",
            "description": "Do the bits it can't reach",
            "critical_success": "You clear every step on the road. There are mince pies, and a little envelope.",
            "success": "Paths clear, neighbours upright.",
            "mild_success": "You do half the road before your arms give in.",
            "mild_failure": "You shovel it onto someone's car.",
            "failure": "You slip on the one patch you missed.",
            "critical_failure": "You shovel so well that you bury a neighbour's front door.",
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Wave from the window",
            "description": "It's freezing out there",
            "critical_success": "The driver honks a tune and lobs you a souvenir bobble hat. A perfect morning in bed.",
            "success": "A cheery wave, a warm brew.",
            "mild_success": "You wave, and feel slightly guilty.",
            "mild_failure": "The grit rattles your window.",
            "failure": "The driver looks genuinely hurt.",
            "critical_failure": "You open the window to apologise and catch a shovelful.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
