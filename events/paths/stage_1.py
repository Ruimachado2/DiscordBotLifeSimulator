# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_fork [paths/fork.py]: stage (in 2 to 5 days)
# Always books:
#   path_stage_2 [paths/stage_2.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# The stage path, part 1 of 3.

EVENT = {
    "id": "path_stage_1",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_fork", "option": "stage", "in_days": [2, 5]},
    "conditions": {"flags": ["path_stage"]},
    "title": "The Replacement",
    "description": "The star of the show has **lost their voice**. The director is looking round the room with tears in their eyes.",
    "options": [
        {
            "label": "Say you know every line",
            "description": "You know some.",
            "critical_success": "You know all of them, to your own astonishment. Flowers follow.",
            "success": "You get through it splendidly.",
            "mild_success": "You get through it.",
            "mild_failure": "You do your own lines in the wrong play.",
            "failure": "You faint in act two.",
            "critical_failure": "You bring the scenery down on Mayor {mayor}.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Make the star a hot lemon drink",
            "key": "make_the_lead_a_hot_lemon",
            "description": "Kindness first.",
            "critical_success": "The voice returns, and the star tells everyone you're the real talent.",
            "success": "The star is grateful and teaches you.",
            "mild_success": "It helps a little.",
            "mild_failure": "Too hot.",
            "failure": "The star now has no voice and a burnt tongue.",
            "critical_failure": "It was washing-up liquid.",
            "effects": {"social": "+M"},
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
