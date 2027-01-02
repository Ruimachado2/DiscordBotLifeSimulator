# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_barbecue_ambition [food_disasters/barbecue_ambition.py]: enrol_it_in_astronaut_school on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_barbecue_ambition, when "enrol_it_in_astronaut_school" went badly.

EVENT = {
    "id": "after_food_barbecue_ambition_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_barbecue_ambition",
        "option": "enrol_it_in_astronaut_school",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Everyone Has Dreams Now",
    "description": "Trying to get your barbecue into astronaut school ended badly for you, but the kitchen heard all about it. This morning the toaster, the kettle and the blender each present you with **an application form of their own**.",
    "options": [
        {
            "label": "Fill them all in",
            "description": "Support every dream, however silly.",
            "critical_success": "The kettle is accepted by a choir, the toaster by an art college, and they're so happy your breakfasts are perfect.",
            "success": "Lots of paperwork, lots of grateful humming.",
            "mild_success": "The blender gets a place on a waiting list. It's thrilled.",
            "mild_failure": "Every form comes back rejected and the kitchen goes into mourning.",
            "failure": "You mix up the envelopes and the toaster is offered a job as a submarine.",
            "critical_failure": "The blender takes its rejection out on the walls.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"appliances": "+1"},
                "success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Give the realism speech",
            "description": "Sit them down and explain what is really possible.",
            "critical_success": "You put it so tenderly that they all decide home is where they shine. The toast has never been better.",
            "success": "They take it well and get back to work.",
            "mild_success": "The kettle agrees. The blender says nothing.",
            "mild_failure": "The toaster turns its back and browns only one side.",
            "failure": "They accuse you of crushing their spirits, loudly, at 6am.",
            "critical_failure": "The whole kitchen goes on strike and you live on takeaway food.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"appliances": "-1"}},
        },
        {
            "label": "Start your own school",
            "description": "Open the Kitchen Academy on the worktop.",
            "critical_success": "Your graduation ceremony is so moving that neighbours pay to watch.",
            "success": "Lessons go well and everyone gets a certificate made of kitchen roll.",
            "mild_success": "They attend, mostly.",
            "mild_failure": "The first lesson ends in a small puddle.",
            "failure": "The blender fails and demands a refund it never paid for.",
            "critical_failure": "The Academy burns down: the barbecue, who was guest speaker, got carried away. You replace the worktop.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
