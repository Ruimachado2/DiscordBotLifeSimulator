# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_crime_1 [paths/crime_1.py]: any option (in 5 to 12 days)
# Always books:
#   path_crime_3 [paths/crime_3.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# The crime path, part 2 of 3.

EVENT = {
    "id": "path_crime_2",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_crime_1", "in_days": [5, 12]},
    "conditions": {"flags": ["path_crime"]},
    "title": "The Inspector Calls",
    "description": "**Inspector Dimmock**, a police officer, is at the door with a notebook and an empty stomach. The back room is full.",
    "options": [
        {
            "label": "Offer a big lunch",
            "description": "He's only human.",
            "critical_success": "Over pudding he tells you exactly which nights he doesn't patrol.",
            "success": "He eats, forgets and leaves.",
            "mild_success": "He eats and leaves, frowning a bit.",
            "mild_failure": "He eats and stays until the evening.",
            "failure": "He asks what's in the back room, between courses.",
            "critical_failure": "He takes the lunch and the back room.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hide it all up the chimney",
            "description": "Fast.",
            "critical_success": "He warms his hands, praises the house and leaves a fiver he'd dropped.",
            "success": "He sees nothing.",
            "mild_success": "He sees one gnome and takes it for yours.",
            "mild_failure": "Something falls down the chimney. You blame birds.",
            "failure": "The chimney gives way.",
            "critical_failure": "It was lit.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"money": "+M", "stress": "+S"},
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
            "choice_sets": {"flags": ["-path_crime"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
