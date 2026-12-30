# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_wobbles_staff_pass [cast/wobbles_staff_pass.py]: give_him_a_drawer on a win (in 3 to 10 days)
# --- End of story links ---

# A Meeting Request From a Drawer

EVENT = {
    "id": "cast_wobbles_pay_rise",
    "title": "A Meeting Request From a Drawer",
    "description": "Your drawer has slid open on its own. Inside is a tiny, formal note from {wobbles}: after careful thought he would like to discuss his salary.",
    "after": {
        "event": "cast_wobbles_staff_pass",
        "option": "give_him_a_drawer",
        "outcome": "win",
        "in_days": [3, 10],
    },
    "once": True,
    "stages": ["adult", "senior"],
    "conditions": {"flags": ["has_job"], "cast": {"wobbles": "met"}},
    "options": [
        {
            "label": "Negotiate",
            "description": "Start low. He's imaginary, not daft.",
            "critical_success": "He's such a tough bargainer that you pick it up, use it upstairs and get a rise of your own.",
            "success": "You settle on one paperclip a week.",
            "mild_success": "Two paperclips and a biscuit.",
            "mild_failure": "He brings charts.",
            "failure": "He walks out of the drawer in protest.",
            "critical_failure": "You're overheard offering a drawer a company car.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "job_performance": "+S"},
            "failure_effects": {"stress": "+S"},
            "performance_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"wobbles": "+1"}},
            "critical_success_sets": {"income": "+2"},
            "failure_sets": {"cast": {"wobbles": "-1"}},
        },
        {
            "label": "Promote him instead",
            "description": "Titles are free.",
            "critical_success": "Senior Drawer Manager. He weeps, and reorganises your whole week so well that people notice.",
            "success": "He is delighted and asks for no money at all.",
            "mild_success": "He accepts, pending a badge.",
            "mild_failure": "He wants a second drawer to manage.",
            "failure": "He starts giving you appraisals.",
            "critical_failure": "He calls a staff meeting and you attend it, out loud.",
            "checks": {"job_performance": 1},
            "effects": {"job_performance": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "performance_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Close the drawer",
            "description": "Slowly.",
            "critical_success": "A second note slides out: 'Quite right. Budgets are tight.' He leaves a drawing of you as a great leader.",
            "success": "He takes the hint and has a nap.",
            "mild_success": "It stays shut until Friday.",
            "mild_failure": "It opens again.",
            "failure": "It opens and shuts all afternoon.",
            "critical_failure": "You slam it on your own fingers, on his behalf.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-XS"},
            "failure_sets": {"cast": {"wobbles": "-1"}},
        },
    ],
}
