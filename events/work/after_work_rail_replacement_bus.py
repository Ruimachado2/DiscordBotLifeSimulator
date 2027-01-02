# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_rail_replacement_bus [work/rail_replacement_bus.py]: walk_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows work_rail_replacement_bus, when "walk_it" went well.

EVENT = {
    "id": "after_work_rail_replacement_bus",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_rail_replacement_bus",
        "option": "walk_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Early Walkers",
    "description": "**Your long walk when the trains stopped** was noticed. A group in bobble hats, the Early Walkers, has left a map through your door: they set off at dawn on Sunday and they'd love a new walker.",
    "options": [
        {
            "label": "Walk with them",
            "description": "Sunrise and sandwiches.",
            "critical_success": "You find an old purse on the hill that nobody can claim, and see the best view of your life.",
            "success": "Fresh air, good company, great flapjack.",
            "mild_success": "A nice walk, mostly uphill.",
            "mild_failure": "They talk about socks for six miles.",
            "failure": "It rains so hard that it falls sideways.",
            "critical_failure": "You follow the wrong hat for three hours and get a taxi home from a stranger's farm.",
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Lead the way",
            "description": "You know a route.",
            "critical_success": "Your route is so lovely that they make you captain and club together for boots.",
            "success": "Everyone follows and nobody gets lost.",
            "mild_success": "A short cut that's slightly longer.",
            "mild_failure": "You lead them into nettles.",
            "failure": "You lead them into a field of confused sheep.",
            "critical_failure": "You lead a huge crowd of bobble hats into the bog, and the council sends a bill.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Walk alone instead",
            "description": "Your own pace.",
            "critical_success": "Foxes, mist and total peace. You come home a new person.",
            "success": "A quiet, lovely walk.",
            "mild_success": "You feel a bit lonely at the stile.",
            "mild_failure": "The Early Walkers overtake you, waving.",
            "failure": "You twist your ankle where nobody can see.",
            "critical_failure": "They find you eating a pasty on a bench at noon and it goes in the newsletter.",
            "effects": {"stress": "-M", "fitness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
        },
    ],
}
