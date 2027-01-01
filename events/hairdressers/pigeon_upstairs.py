# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_big_day_updo [hairdressers/big_day_updo.py]: go_taller on mild failure (next day)
# May book:
#   hair_pigeon_spring [hairdressers/pigeon_spring.py]: let_it_stay_until_spring on a win (in 10 to 20 days)
# --- End of story links ---

# The Upstairs Tenant

EVENT = {
    "id": "hair_pigeon_upstairs",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "hair_big_day_updo",
        "option": "go_taller",
        "outcome": "mild_failure",
        "in_days": 1,
    },
    "title": "The Upstairs Tenant",
    "description": "You have not had the heart to take the tall hairdo down, and the pigeon that moved into it has not had the heart to leave. It has brought twigs.",
    "options": [
        {
            "label": "Coax it out with seed",
            "description": "A gentle eviction.",
            "critical_success": "It steps out, bows and leaves you a small shiny button as rent.",
            "success": "It follows the seed out and takes its twigs with it.",
            "mild_success": "It comes out for the seed, eats it and goes back in. You take the hair down round it.",
            "mild_failure": "You've attracted two more.",
            "failure": "It refuses the seed and complains all afternoon, into your ear.",
            "critical_failure": "Every pigeon at the bus station has now heard there's a room going.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Wash the whole thing out",
            "description": "Water. Lots of it.",
            "critical_success": "The tower comes down, the pigeon sails off and your hair has never felt so clean.",
            "success": "A long soak, and you are a normal height again.",
            "mild_success": "Your hair comes down. Most of the twigs don't.",
            "mild_failure": "The pigeon joins you in the bath.",
            "failure": "The hairspray holds. You're now a wet tower.",
            "critical_failure": "The nest blocks the plughole and floods the landing.",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": -170},
        },
        {
            "label": "Let it stay until spring",
            "description": "Who are you to judge?",
            "critical_success": "You become a much-loved local feature. A child draws you for a school project.",
            "success": "You and the pigeon settle into a routine. It's oddly soothing.",
            "mild_success": "It stays, on the understanding that there'll be no eggs.",
            "mild_failure": "It lays an egg.",
            "failure": "It has friends round.",
            "critical_failure": "A man from the council wants to know whether you're registered as a building.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
