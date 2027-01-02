# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   life_no_internet [life_admin/no_internet.py]: any option (next day)
# --- End of story links ---

# Part two: what you did without it.

EVENT = {
    "id": "life_offline_week",
    "followup_only": True,
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Life Offline",
    "description": "Whatever happened to the box, you've got used to an evening without it. There are things here. Books. A window. Other people.",
    "options": [
        {
            "label": "Take up a paper hobby",
            "description": "Jigsaws.",
            "critical_success": "You win the post office jigsaw prize.",
            "success": "Finished, and framed.",
            "mild_success": "A nice, slow evening with lots of tiny pieces.",
            "mild_failure": "You finish the edges.",
            "failure": "A thousand pieces of sky. You give up.",
            "critical_failure": "The last piece is missing and you take it personally.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Knock on doors",
            "description": "Talk to humans.",
            "critical_success": "A street party suddenly starts.",
            "success": "You've made an actual friend.",
            "mild_success": "A good chat over a fence.",
            "mild_failure": "One short, awkward cup of tea.",
            "failure": "Everyone's out, or pretending.",
            "critical_failure": "You interrupt something that can't be unseen.",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "social": "-S",
            },
            "checks": {
                "social": 1,
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+2",
                },
                "success": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Sleep",
            "description": "Finally.",
            "critical_success": "You wake so fresh that people ask what you've done.",
            "success": "The best sleep in years.",
            "mild_success": "Eight whole hours.",
            "mild_failure": "A bad night's sleep, but an early one.",
            "failure": "You lie awake wondering what's happening online.",
            "critical_failure": "You oversleep by a day and miss your own dentist.",
            "effects": {
                "health": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
