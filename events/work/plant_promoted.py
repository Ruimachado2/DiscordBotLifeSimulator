# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   work_yucca_appraisal [work/yucca_appraisal.py]: congratulate_your_new_boss on a win (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# Promoted Over You

EVENT = {
    "id": "work_plant_promoted",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "Promoted Over You",
    "description": (
        "The new promotions list is out. You applied for Team Leader. You did not get it. "
        "It went to the yucca plant in the corner, which has been at the company longer "
        "than you and 'never once complained'.\n\n"
        "The yucca now has its own parking space."
    ),
    "options": [
        {
            "label": "Congratulate your new boss",
            "description": "Be gracious. Water it, even.",
            "critical_success": "The yucca appreciates your attitude and makes you its right-hand person. You get a raise and a desk by the window, next to it.",
            "success": "You become the yucca's trusted deputy. In practice you do everything and it takes the credit, but the pay's better.",
            "mild_success": "The yucca seems to like you. Its leaves turn towards you in meetings, and a small raise appears. Small wins.",
            "mild_failure": "You overwater it. It drops a leaf on your desk. Everyone knows what that means.",
            "failure": "The yucca puts you on a performance plan. It's a single sheet of paper with a picture of the sun on it. You don't understand it at all.",
            "critical_failure": "You knock its pot over while congratulating it. The yucca says nothing, but your appraisal says 'violent'.",
            "performance_lost": {"failure": "-S", "critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "sets": {"income": "+2"},
        },
        {
            "label": "Demand a recount",
            "description": "There's no way a plant beat you fairly.",
            "critical_success": "You prove the yucca's references were written by a cheese plant. It's demoted to Reception and you get the job.",
            "success": "HR reviews the decision and finds it 'technically sound but botanically awkward'. They give you a raise to make it go away.",
            "mild_success": "The decision stands, but you get a small raise and an apology card. Signed by the yucca.",
            "mild_failure": "HR read your complaint, then pass it to the yucca. The yucca does nothing, menacingly.",
            "failure": "The recount gives the yucca even more votes. A cactus from Finance now ranks above you too.",
            "critical_failure": "The recount reveals you were never on the promotions list. You were on the 'reassign to the plant room' list.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "money": "+M"},
            "sets": {"income": "+3"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Become a plant yourself",
            "description": "Sit very still. Photosynthesise. Wait.",
            "critical_success": "You sit so still for so long that you're promoted to Head of Department. Nobody can tell the difference.",
            "success": "You stop talking in meetings and lean towards the window. Management are impressed by your 'quiet leadership'.",
            "mild_success": "Someone waters you. It's not ideal, but it's the most attention you've had all year.",
            "mild_failure": "The cleaner tries to repot you. There's a scuffle. There's soil everywhere.",
            "failure": "You sit so still you get a crick in your neck and miss three real deadlines. The yucca notes it.",
            "critical_failure": "You're moved to the garden centre's clearance aisle by mistake. You're there for a weekend before anyone finds you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "critical_success_sets": {"income": "+2"},
        },
        {
            "label": "Quietly look for another job",
            "description": "Somewhere with fewer plants in charge.",
            "critical_success": "A rival company snaps you up with better pay and a proper job title. Your new boss is a human. Mostly.",
            "success": "You land a better job across town. On your last day the yucca drops a single leaf. You choose to see it as a goodbye.",
            "mild_success": "You get a new job with slightly better pay. The boss is a fern, but a fair one.",
            "mild_failure": "Every interview asks why you want to leave. 'A plant' is apparently not a good answer.",
            "failure": "Your old company finds your CV on the printer. The yucca now watches you constantly.",
            "critical_failure": "The new job's interview panel is the yucca's cousins. Word gets back. You're blacklisted across the potted community.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "money": "+S"},
            "sets": {"income": "+2"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
