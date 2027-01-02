# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_committee_1 [paths/committee_1.py]: any option (in 5 to 12 days)
# Always books:
#   path_committee_3 [paths/committee_3.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# The committee path, part 2 of 3.

EVENT = {
    "id": "path_committee_2",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_committee_1", "in_days": [5, 12]},
    "conditions": {"flags": ["path_committee"]},
    "title": "The Vote Of No Confidence",
    "description": "The person in charge of the committee wants you to **back them** in a vote on whether they keep the job. Their rival has brought better biscuits.",
    "options": [
        {
            "label": "Back the chair",
            "description": "Loyalty.",
            "critical_success": "The chair, your leader, keeps the job and makes you their right-hand helper, with expenses paid.",
            "success": "The chair survives, and remembers.",
            "mild_success": "A narrow thing. The chair sends a card.",
            "mild_failure": "The chair loses the job, and you're seen holding their coat.",
            "failure": "You vote twice by mistake.",
            "critical_failure": "The chair turns out to have resigned on Friday.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Stand yourself",
            "description": "Why not you?",
            "critical_success": "You win easily, by seven votes.",
            "success": "You get so many votes that both of them now want you on their side.",
            "mild_success": "Three votes, and one's yours.",
            "mild_failure": "One vote. Yours.",
            "failure": "Nobody supports you, so you can't stand.",
            "critical_failure": "You're voted off the committee for tea.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+M"},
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
