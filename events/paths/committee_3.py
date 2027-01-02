# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_committee_2 [paths/committee_2.py]: any option (in 5 to 12 days)
# --- End of story links ---

# The committee path, part 3 of 3.

EVENT = {
    "id": "path_committee_3",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_committee_2", "in_days": [5, 12]},
    "conditions": {"flags": ["path_committee"]},
    "title": "The Chain Of Office",
    "description": "There's a **chain** going spare, the big necklace that a person in charge wears. It is very heavy, with a small painted duck. It's yours if you can get through the dinner.",
    "options": [
        {
            "label": "Make the speech",
            "description": "Short, with one joke.",
            "critical_success": "The joke is so good they put it on a plaque. The chain is yours.",
            "success": "A fine speech. The duck is yours.",
            "mild_success": "They clap at the end, chiefly because it's the end.",
            "mild_failure": "The joke lands on the vicar.",
            "failure": "You read out the drains agenda.",
            "critical_failure": "The chain goes over your head and takes your dignity with it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["path_committee_top"]},
        },
        {
            "label": "Let the duck decide",
            "description": "Spin the chain.",
            "critical_success": "The duck stops on you and quacks. Nobody argues.",
            "success": "It points at you, near enough.",
            "mild_success": "It points between you and the clerk, and you're nearer.",
            "mild_failure": "It points at the soup.",
            "failure": "It flies off.",
            "critical_failure": "It lands in the chair's eye.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["path_committee_top"]},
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
