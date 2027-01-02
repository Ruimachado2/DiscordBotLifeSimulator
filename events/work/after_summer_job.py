# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   summer_job [work/summer_job.py]: enjoy_your_summer on a win (in 2 to 8 days)
# --- End of story links ---

# Follows summer_job, when "enjoy_your_summer" went well.

EVENT = {
    "id": "after_summer_job",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "summer_job",
        "option": "enjoy_your_summer",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "conditions": {"flags": ["-has_job"]},
    "title": "The Summer Reunion",
    "description": "That **summer you spent simply enjoying yourself** is back. Someone you met back then has posted you half a friendship bracelet and a note: 'Same place, same silly hats, Saturday?'",
    "options": [
        {
            "label": "Go along",
            "description": "Find the hat.",
            "critical_success": "It's just as good the second time, and you come home with money the group saved and forgot about.",
            "success": "You laugh until your face hurts.",
            "mild_success": "It's smaller and colder than you remember, but nice.",
            "mild_failure": "Everybody has jobs now and talks about them.",
            "failure": "You're the only one in a hat.",
            "critical_failure": "It's the wrong Saturday and you spend it alone on a wet beach in a sombrero.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Host it yourself",
            "description": "Invite the whole lot round.",
            "critical_success": "The party of the year. They leave you thank-you money in the biscuit tin.",
            "success": "A crowded, happy evening.",
            "mild_success": "Half of them turn up, which is enough.",
            "mild_failure": "They eat everything by seven.",
            "failure": "A tent pole goes through a window.",
            "critical_failure": "It becomes a week-long festival in your front garden, and the neighbours come to complain.",
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-M",
                "critical_failure": "-M",
            },
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Save up for next summer",
            "description": "Grown-up of you.",
            "critical_success": "You pick up some odd jobs and end the week far richer than you expected.",
            "success": "A tidy little pile starts to grow.",
            "mild_success": "You save a bit and miss them a bit.",
            "mild_failure": "You work through a sunny Saturday and they send photos.",
            "failure": "The odd job is cleaning gutters, mostly with your face.",
            "critical_failure": "You're paid in expired vouchers and hear it was the best party ever.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "honest",
        },
    ],
}
