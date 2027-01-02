# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_job_cheese_cave [weird_jobs/after_job_cheese_cave.py]: record_yourself_for_the_cave on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_job_cheese_cave, when "record_yourself_for_the_cave" went badly.

EVENT = {
    "id": "then_job_cheese_cave",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_job_cheese_cave",
        "option": "record_yourself_for_the_cave",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Live in the Cave",
    "description": "**Your recording for the cheese cave did not work.** Gwen says there is no other choice: the cheeses want the real you, and she has made up a camp bed between the shelves.",
    "options": [
        {
            "label": "Spend the night singing",
            "description": "Bring a jumper",
            "critical_success": "By dawn every cheese is perfect. Gwen pays you very well and sends you home with the best one.",
            "success": "They ripen beautifully and you sleep well after.",
            "mild_success": "Most settle. The brie still refuses.",
            "mild_failure": "Your voice goes at about two.",
            "failure": "You nod off and roll into the gorgonzola.",
            "critical_failure": "The camp bed folds up with you in it and takes down a whole shelf, which you pay for.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Teach Gwen the song",
            "description": "She has lungs",
            "critical_success": "Gwen turns out to have a voice like an angel and gives you a cheese a month out of sheer joy.",
            "success": "She picks it up. The cheeses accept her.",
            "mild_success": "They accept her on alternate verses.",
            "mild_failure": "She sings it as a march.",
            "failure": "The cheeses want a duet for ever.",
            "critical_failure": "She yodels, and a round cheese cracks in two.",
            "effects": {"social": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Tell her to let them sulk",
            "description": "They'll get over it",
            "critical_success": "They ripen out of pure spite into something magnificent, and Gwen sends you a share.",
            "success": "They come round eventually.",
            "mild_success": "Some come round.",
            "mild_failure": "Gwen looks at you as if you've left a child.",
            "failure": "The cellar smells of resentment all the way to the village.",
            "critical_failure": "The little cheddar follows you home and sobs in your fridge.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
