# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_soup_taster [weird_jobs/soup_taster.py]: sneak_a_flask_in on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_soup_taster, when "sneak_a_flask_in" went badly.

EVENT = {
    "id": "after_job_soup_taster_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_soup_taster",
        "option": "sneak_a_flask_in",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Smell of Soup",
    "description": "Your business with the flask of factory soup did not go well, and **the smell has followed you about ever since**. It's strongest in quiet rooms.\n\nPeople keep saying they suddenly fancy a bread roll.",
    "options": [
        {
            "label": "Scrub it all out",
            "description": "Baths, soap, the hot wash.",
            "critical_success": "You come out smelling like a field of flowers, and find a forgotten coin or two in every pocket you empty.",
            "success": "Gone at last. You smell of nothing, which is lovely.",
            "mild_success": "Gone, except behind one ear.",
            "mild_failure": "Now you smell of soup and soap.",
            "failure": "Your best top shrinks to doll size.",
            "critical_failure": "The washing machine itself starts smelling of leek and potato, and needs repairs.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Make it your special smell",
            "key": "make_it_your_signature",
            "description": "Be proud of the smell.",
            "critical_success": "People flock to you. Apparently you smell like being looked after, and you've never had so many friends.",
            "success": "People like to talk about it, in a friendly way.",
            "mild_success": "One person likes it very much.",
            "mild_failure": "People keep well away from you on the bus.",
            "failure": "A dog, not yours, won't leave you alone.",
            "critical_failure": "A crowd of hungry strangers follows you home with spoons.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Guess the recipe",
            "description": "You're practically wearing it.",
            "critical_success": "You crack it exactly, make a huge pot and sell it by the bowl to everyone in the street.",
            "success": "A very good soup. You're proud.",
            "mild_success": "It's close, if a bit watery.",
            "mild_failure": "It tastes of flask.",
            "failure": "You scald your wrist and waste all the vegetables.",
            "critical_failure": "Your pan boils over and the whole place smells of it for good.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
    ],
}
