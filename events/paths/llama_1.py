# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_fork [paths/fork.py]: llama (in 2 to 5 days)
# Always books:
#   path_llama_2 [paths/llama_2.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# The llama path, part 1 of 3.

EVENT = {
    "id": "path_llama_1",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_fork", "option": "llama", "in_days": [2, 5]},
    "conditions": {"flags": ["path_llama"]},
    "title": "The Leaflet Round",
    "description": "Your first task: **four hundred leaflets** before dusk. The Lesser Llama does not like a soggy one.",
    "options": [
        {
            "label": "Do every single door",
            "description": "Humbly.",
            "critical_success": "Somebody at the last door has been waiting years for a leaflet and presses a gift on you.",
            "success": "All delivered, all dry.",
            "mild_success": "All delivered, some damp.",
            "mild_failure": "A dog takes a hundred.",
            "failure": "It rains.",
            "critical_failure": "You've done the next town, which has a rival llama.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave them all at the café",
            "description": "Efficient.",
            "critical_success": "The café is full of people looking for the meaning of life. They say you're a genius.",
            "success": "They all get taken.",
            "mild_success": "Some are used as coasters.",
            "mild_failure": "They're used to light the stove.",
            "failure": "One of the llama cult's leaders was in the café.",
            "critical_failure": "They're returned to you, one by one, by the whole congregation.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": 15},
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
            "choice_sets": {"flags": ["-path_llama", "-llama_follower"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
