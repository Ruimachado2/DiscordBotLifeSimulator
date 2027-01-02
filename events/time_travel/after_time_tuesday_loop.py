# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_tuesday_loop [time_travel/tuesday_loop.py]: save_the_pie on a loss (in 2 to 8 days)
# May book:
#   then_time_tuesday_loop [time_travel/then_time_tuesday_loop.py]: ask_him_what_he_remembers on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows time_tuesday_loop, when "save_the_pie" went badly.

EVENT = {
    "id": "after_time_tuesday_loop",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_tuesday_loop",
        "option": "save_the_pie",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Man With the Pie",
    "description": "**You tried to save the pie on that endless Tuesday and it did not go to plan.** It's Tuesday again, only an ordinary one, you hope, and a man carrying a pie is looking at you as if he knows you.",
    "options": [
        {
            "label": "Buy him a new pie",
            "description": "Make it right.",
            "critical_success": "He's so touched that he gives you the family recipe, and you've never eaten better.",
            "success": "He beams, and you share it on a bench.",
            "mild_success": "He accepts, but says it isn't the same pie.",
            "mild_failure": "The shop only has one left, and a pigeon wants it too.",
            "failure": "You drop the new one too. He watches it go.",
            "critical_failure": "You both fall in the new pie, and the radio starts that song.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Ask him what he remembers",
            "description": "Choose your words.",
            "critical_success": "He remembers it fondly: nobody had ever tried to help him before. You feel wonderfully light.",
            "success": "He only remembers a nice face. Phew.",
            "mild_success": "He remembers some of it, mainly the landing.",
            "mild_failure": "He remembers all of it, and has complaints.",
            "failure": "He thinks you've been following him.",
            "critical_failure": "He remembers every Tuesday, in order, and starts at the first.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Cross the road",
            "description": "No more pies.",
            "critical_success": "You cross, find a fiver on the far pavement and never look back.",
            "success": "You get away easily. The day carries on.",
            "mild_success": "You escape, but the smell of pastry follows.",
            "mild_failure": "You walk into a lamp post looking over your shoulder.",
            "failure": "He calls your name across the street. How does he know it?",
            "critical_failure": "A pigeon drops off a roof onto you, just at the worst moment.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_gained": {"critical_success": "+XS"},
            "critical_failure_effects": {"health": -20},
        },
    ],
}
