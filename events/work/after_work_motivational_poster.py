# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_motivational_poster [work/motivational_poster.py]: draw_a_moustache_on_the_lighthouse on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows work_motivational_poster, when "draw_a_moustache_on_the_lighthouse" went badly.

EVENT = {
    "id": "after_work_motivational_poster",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_motivational_poster",
        "option": "draw_a_moustache_on_the_lighthouse",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Artist Would Like a Word",
    "description": "**Your moustache on the lighthouse poster** has found its way to the person who painted it. She's small, wears a painting apron and has walked from the coast with the poster under her arm.",
    "options": [
        {
            "label": "Apologise sincerely",
            "description": "No excuses.",
            "critical_success": "She admits it needed one all along and pays you for the collaboration.",
            "success": "She forgives you over a pot of tea.",
            "mild_success": "She accepts, and draws one on you.",
            "mild_failure": "She cries about her brushwork.",
            "failure": "She'd like money for it, with every cost listed.",
            "critical_failure": "You gesture with your tea and finish off the lighthouse for good.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Defend it as art",
            "description": "It's a bold new version.",
            "critical_success": "Critics agree. A gallery buys it and you get half.",
            "success": "She goes quiet, then nods. You're colleagues now.",
            "mild_success": "She allows that the left side works.",
            "mild_failure": "She asks you to explain it, for an hour.",
            "failure": "She paints a very unflattering picture of you.",
            "critical_failure": "The unflattering picture goes on every desk in head office with the word 'JOURNEY'.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Sit for a portrait",
            "description": "Let her do the same to you.",
            "critical_success": "It's so magnificent that it sells and she shares the takings.",
            "success": "She paints you with a fine moustache. It suits you.",
            "mild_success": "You sit for hours and get a sore neck.",
            "mild_failure": "You're painted as the lighthouse. On fire.",
            "failure": "The paint won't wash off.",
            "critical_failure": "She paints the portrait directly on your front door and charges for the paint.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
