# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_stage_1 [paths/stage_1.py]: any option (in 5 to 12 days)
# Always books:
#   path_stage_3 [paths/stage_3.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# The stage path, part 2 of 3.

EVENT = {
    "id": "path_stage_2",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_stage_1", "in_days": [5, 12]},
    "conditions": {"flags": ["path_stage"]},
    "title": "The Reviewer",
    "description": "**The man from the local newspaper**, who writes about shows, is in the third row, sharpening a pencil.",
    "options": [
        {
            "label": "Give it everything",
            "description": "All of it.",
            "critical_success": "'A star is born, and it's ours.' It's framed in the chip shop.",
            "success": "A warm review, with your name spelled right.",
            "mild_success": "He writes only: 'Was there, and could be heard.'",
            "mild_failure": "He writes only one word: 'Loud.'",
            "failure": "No review. He left at the interval.",
            "critical_failure": "The review is about your shoes.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Do it small and true",
            "description": "Barely move.",
            "critical_success": "He puts his pencil down and cries. National papers ring.",
            "success": "He calls it quiet and simple, and means it as praise.",
            "mild_success": "He calls it very quiet.",
            "mild_failure": "He didn't notice you come on.",
            "failure": "He thought you were one of the people who move the scenery.",
            "critical_failure": "He reviews you as a hat stand.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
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
            "choice_sets": {"flags": ["-path_stage"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
