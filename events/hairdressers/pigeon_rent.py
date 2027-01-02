# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_pigeon_spring [hairdressers/pigeon_spring.py]: offer_it_the_hat_stand_instead on a win (in 5 to 14 days)
# --- End of story links ---

# Follows moving the pigeon onto the hat stand.

EVENT = {
    "id": "hair_pigeon_rent",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Rent Day on the Hat Stand",
    "description": "The pigeon you moved to the hat stand has decided that a proper tenant pays rent. It has set out its payment on a saucer: a button, two crumbs and half a bus ticket.",
    "after": {
        "event": "hair_pigeon_spring",
        "option": "offer_it_the_hat_stand_instead",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "once": True,
    "options": [
        {
            "label": "Accept it graciously",
            "description": "Business is business.",
            "critical_success": "Under the bus ticket is a folded note of real money. You don't ask.",
            "success": "You write it a receipt. It is deeply satisfied.",
            "mild_success": "You take the button and leave it the crumbs.",
            "mild_failure": "You take a crumb. It was the wrong crumb.",
            "failure": "You laugh, and it takes the lot back.",
            "critical_failure": "It wants a tenancy agreement, and pecks holes in every draft.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask for more",
            "description": "That's a very good hat stand.",
            "critical_success": "It returns with a coin in its beak, then another.",
            "success": "You settle on two buttons a week.",
            "mild_success": "It adds one crumb and calls that final.",
            "mild_failure": "It goes to look at other hat stands, making sure you notice.",
            "failure": "It reports you to a gathering on the roof.",
            "critical_failure": "A rent strike. The whole gutter joins in and you pay to have it cleaned.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let it off the rent",
            "description": "What are friends for?",
            "critical_success": "It's so touched that it tidies the whole hallway.",
            "success": "It coos, pockets the saucer and settles in.",
            "mild_success": "It accepts, a little offended.",
            "mild_failure": "It insists, and follows you about with the button.",
            "failure": "It takes charity very badly and sulks on your coat.",
            "critical_failure": "It invites others to live rent free.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
