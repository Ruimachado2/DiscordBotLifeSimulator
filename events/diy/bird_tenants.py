# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   diy_birdhouse [diy/birdhouse.py]: follow_the_plan on a win (in 6 to 14 days)
# --- End of story links ---

# Somebody has moved into the bird box.

EVENT = {
    "id": "diy_bird_tenants",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Tenants",
    "after": {
        "event": "diy_birdhouse",
        "option": "follow_the_plan",
        "outcome": "win",
        "in_days": [6, 14],
    },
    "description": "Your bird box is occupied. There are tiny curtains, a lot of shouting at five in the morning, and somebody inside would like a word about the roof.",
    "options": [
        {
            "label": "Fix the roof",
            "description": "A landlord's duty.",
            "critical_success": "The roof is so good that they name their first chick after you, as far as anyone can tell.",
            "success": "Dry and snug. The shouting drops to a chirp.",
            "mild_success": "You patch it with a yoghurt lid. It'll do.",
            "mild_failure": "You get dive-bombed on the ladder.",
            "failure": "The whole box comes off the wall and they move into your coat.",
            "critical_failure": "They move out, loudly, and tell every bird in the district.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put out seed for rent day",
            "key": "put_out_rent_time_seed",
            "description": "Keep them happy.",
            "critical_success": "They pay you back with a gold earring somebody lost years ago.",
            "success": "A very happy household. The birds now start singing at a sensible time.",
            "mild_success": "They eat it and complain about the variety.",
            "mild_failure": "A squirrel gets there first.",
            "failure": "Forty sparrows turn up claiming to live there too.",
            "critical_failure": "A goose eats the seed, then eyes the box.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Watch from the window",
            "description": "Don't get involved.",
            "critical_success": "You see all five chicks fledge in one glorious morning.",
            "success": "Better than anything on the telly.",
            "mild_success": "You watch a lot of worms being eaten.",
            "mild_failure": "They notice and draw the tiny curtains.",
            "failure": "You miss work on the big day and they didn't even fledge.",
            "critical_failure": "They report you for spying on them.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "You watch all day for the big moment, and it happens while you're in the loo.",
                }
            ],
        },
    ],
}
