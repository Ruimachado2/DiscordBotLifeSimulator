# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_stage_2 [paths/stage_2.py]: any option (in 5 to 12 days)
# --- End of story links ---

# The stage path, part 3 of 3.

EVENT = {
    "id": "path_stage_3",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_stage_2", "in_days": [5, 12]},
    "conditions": {"flags": ["path_stage"]},
    "title": "Top Of The Bill",
    "description": "The theatre on the pier wants **you**, alone, as the main star, one night only. There are three hundred seats.",
    "options": [
        {
            "label": "Walk out and do it",
            "description": "Lights up.",
            "critical_success": "The crowd calls you back three times. Grown people carry you to the chip shop.",
            "success": "A full house and a standing ovation.",
            "mild_success": "Half a house, all of them kind.",
            "mild_failure": "Twelve people and a gull.",
            "failure": "The curtain stays down. You perform anyway, to it.",
            "critical_failure": "The pier sways, and so do you, and then you're sick.",
            "checks": {"social": 1},
            "effects": {"happiness": "+XL", "money": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["path_stage_top"]},
        },
        {
            "label": "Bring the whole company on",
            "description": "Share it.",
            "critical_success": "The show runs all summer and you're all paid.",
            "success": "A lovely night for everyone.",
            "mild_success": "A crowded, cheerful muddle.",
            "mild_failure": "They take all the attention from you.",
            "failure": "The horse's back half falls off the pier.",
            "critical_failure": "They do the show without you.",
            "effects": {"social": "+L", "stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["path_stage_top"]},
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
