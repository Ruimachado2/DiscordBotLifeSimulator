# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_name_the_gritter [bureaucracy/council_name_the_gritter.py]: campaign_for_gritty_mcgritface on a loss (in 2 to 8 days)
# May book:
#   then_council_name_the_gritter [bureaucracy/then_council_name_the_gritter.py]: disband_with_honour on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_name_the_gritter, when "campaign_for_gritty_mcgritface" went badly.

EVENT = {
    "id": "after_council_name_the_gritter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_name_the_gritter",
        "option": "campaign_for_gritty_mcgritface",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Cause Lives On",
    "description": "Your **campaign for Gritty McGritface** came unstuck. But a few loyal supporters have gathered at your door with leftover posters, asking what happens now.",
    "options": [
        {
            "label": "Paint it on a wheelbarrow",
            "description": "An unofficial gritter",
            "critical_success": "The barrow becomes a town treasure. It leads the winter parade with you pushing.",
            "success": "The barrow looks superb and children salute it.",
            "mild_success": "The paint runs a bit, but the spirit is there.",
            "mild_failure": "You spell it 'Gritty McGrifface'.",
            "failure": "The barrow tips its grit on your own path.",
            "critical_failure": "It rolls away down the hill and into a parked scooter.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Appeal to the mayor",
            "description": "One last dignified try",
            "critical_success": "Mayor {mayor} laughs until the chain rattles and lets you name the backup shovel.",
            "success": "You get a kind hearing and a small concession: a nickname in the minutes.",
            "mild_success": "The mayor promises to say it once, privately.",
            "mild_failure": "The mayor is out, looking at gravel.",
            "failure": "The mayor has had quite enough of the word 'McGritface'.",
            "critical_failure": "You're banned from the depot and its surroundings.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-2"},
            },
        },
        {
            "label": "Disband with honour",
            "description": "A short speech and biscuits",
            "critical_success": "Your farewell speech is so moving that they present you with a golden pinch of grit.",
            "success": "Everyone shakes hands and goes home content.",
            "mild_success": "Most go. One keeps the megaphone.",
            "mild_failure": "They say you never really believed.",
            "failure": "A splinter group forms in your kitchen.",
            "critical_failure": "The splinter group grits your doorstep so deeply you can't find the step.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S", "stress": "+M"},
        },
    ],
}
