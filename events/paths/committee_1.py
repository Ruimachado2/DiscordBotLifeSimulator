# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_fork [paths/fork.py]: committee (in 2 to 5 days)
# Always books:
#   path_committee_2 [paths/committee_2.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# The committee path, part 1 of 3.

EVENT = {
    "id": "path_committee_1",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_fork", "option": "committee", "in_days": [2, 5]},
    "conditions": {"flags": ["path_committee"]},
    "title": "The Drains Sub-Committee",
    "description": "You've been given **the drains**. Nobody has wanted them since the incident, and the list of things to discuss is ninety pages long.",
    "options": [
        {
            "label": "Read all ninety pages",
            "description": "Somebody has to.",
            "critical_success": "On page 84 you find a forgotten budget, and the credit is all yours.",
            "success": "You know more than anyone, and it shows.",
            "mild_success": "You get to page 50, which is further than the chair.",
            "mild_failure": "You read the wrong year's.",
            "failure": "You fall asleep in them and wake with page 12 on your cheek.",
            "critical_failure": "You discover you're personally liable.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Go down and look",
            "description": "Bring wellies.",
            "critical_success": "You unblock the lot with one poke. The street cheers from the windows.",
            "success": "You find the problem. It's a shoe.",
            "mild_success": "You find a problem.",
            "mild_failure": "You lose a welly.",
            "failure": "You come up smelling of very old drains.",
            "critical_failure": "The drain wins.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Walk away from all this",
            "description": "The other doors stay shut.",
            "critical_success": "They give you a send-off so good you keep the presents.",
            "success": "A clean break, and a good night's sleep.",
            "mild_success": "They let you go, sulkily.",
            "mild_failure": "You leave, but forget your coat and have to go back.",
            "failure": "It takes four meetings before you're allowed to leave.",
            "critical_failure": "They take it badly and follow you about for a week.",
            "choice_sets": {"flags": ["-path_committee"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
