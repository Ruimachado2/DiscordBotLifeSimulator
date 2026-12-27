# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_small_book_review [the_park/small_book_review.py]: volunteer_to_patrol_the_pond on a big win (in 5 to 14 days)
# --- End of story links ---

# The Pond Patrol Is Called Out

EVENT = {
    "id": "park_pond_patrol",
    "title": "The Pond Patrol Is Called Out",
    "description": "The park keeper is on your doorstep, out of breath. Since your patrol went so well, he'd like you back: a man has arrived at the pond with an entire bakery tray.",
    "after": {
        "event": "park_small_book_review",
        "option": "volunteer_to_patrol_the_pond",
        "outcome": "big_win",
        "in_days": [5, 14],
    },
    "once": True,
    "stages": ["teen", "young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Reason with the man",
            "description": "One grown-up to another.",
            "critical_success": "He's so moved that he takes up oats, and buys you a bun that was never meant for the pond.",
            "success": "He sees sense and takes his tray home.",
            "mild_success": "He goes, shedding only a few crumbs.",
            "mild_failure": "He says he pays his rates.",
            "failure": "He throws the lot while you're still on your first point.",
            "critical_failure": "He recruits you, and you're caught holding the tray.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Guard the water's edge",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_walking_club",
                                "option": "lead_at_a_gentle_pace",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The Slow Club strolls up and forms a wall, very gradually. Nothing reaches the water.",
                    "mild_failure": "The Slow Club comes to help, and hasn't arrived yet. The ducks go round you.",
                }
            ],
            "description": "Arms wide.",
            "critical_success": "You catch every crust in mid-air. The keeper has to sit down.",
            "success": "Nothing reaches the water. A proud day.",
            "mild_success": "One croissant gets through.",
            "mild_failure": "The ducks go round you.",
            "failure": "You catch a bap with your face and lose your footing.",
            "critical_failure": "You go in with the tray. The ducks have never had such a day.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Say you've retired",
            "description": "A good patrol knows when to stop.",
            "critical_success": "The keeper is so touched that he brings you a flask of soup to mark your service.",
            "success": "He nods and goes off to face it alone.",
            "mild_success": "He says he'll keep the post open, just in case.",
            "mild_failure": "He looks very small going back up the path.",
            "failure": "The ducks see you not helping.",
            "critical_failure": "He writes 'deserted' in the very small book.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
