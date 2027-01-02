# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_llama_2 [paths/llama_2.py]: any option (in 5 to 12 days)
# --- End of story links ---

# The llama path, part 3 of 3.

EVENT = {
    "id": "path_llama_3",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_llama_2", "in_days": [5, 12]},
    "conditions": {"flags": ["path_llama"]},
    "title": "The Keeper Of The Bell",
    "description": "The cult's leaders will choose a **Keeper of the Bell**. The bell is very small, and it's never been rung properly.",
    "options": [
        {
            "label": "Ring it softly",
            "description": "Barely.",
            "critical_success": "One perfect note. Every llama for miles turns its head. The bell is yours.",
            "success": "A good small ring. You're Keeper.",
            "mild_success": "It's a sort of clink. It'll do.",
            "mild_failure": "No sound at all.",
            "failure": "The bit inside that makes the noise falls out.",
            "critical_failure": "It rings like a fire engine.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["path_llama_top"]},
        },
        {
            "label": "Say someone else deserves it",
            "description": "Humblest of all.",
            "critical_success": "The elders faint at the humility of it and give you the bell and the scarf.",
            "success": "They insist it's you.",
            "mild_success": "They think about it and give it to you anyway.",
            "mild_failure": "They agree with you.",
            "failure": "Ottoline gets it and looks at you.",
            "critical_failure": "You're thought to be showing off.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["path_llama_top"]},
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
