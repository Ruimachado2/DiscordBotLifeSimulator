# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_wobbles_job_interview [cast/wobbles_job_interview.py]: let_him_feed_you_answers on a win (in 2 to 8 days)
# May book:
#   cast_wobbles_pay_rise [cast/wobbles_pay_rise.py]: give_him_a_drawer on a win (in 3 to 10 days), if its conditions hold
# --- End of story links ---

# Captain Wobbles thinks helping at the interview got him a job too.

EVENT = {
    "id": "cast_wobbles_staff_pass",
    "title": "Where's My Staff Pass?",
    "stages": [
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "has_job",
        ],
        "cast": {
            "wobbles": "met",
        },
    },
    "after": {
        "event": "cast_wobbles_job_interview",
        "option": "let_him_feed_you_answers",
        "outcome": "win",
        "in_days": [
            2,
            8,
        ],
    },
    "once": True,
    "description": "{wobbles} is waiting at your work with a packed lunch. 'They hired you for that answer,' he says, 'and it was my answer. So which desk is mine?'",
    "options": [
        {
            "label": "Give him a drawer",
            "description": "A junior position.",
            "critical_success": "He reorganises it with such skill that you never lose anything again. Your work has never gone so well.",
            "success": "He's thrilled with the drawer and very quiet in it.",
            "mild_success": "He sits in it until lunch.",
            "mild_failure": "He wants a drawer with a window.",
            "failure": "He keeps calling meetings from inside it.",
            "critical_failure": "You're caught saying goodnight to a drawer, at length, by somebody important.",
            "checks": {
                "job_performance": 1,
            },
            "effects": {
                "job_performance": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "wobbles": "+1",
                },
            },
        },
        {
            "label": "Explain that he's freelance",
            "description": "He can send bills. Imaginary ones.",
            "critical_success": "He's never felt so professional. He buys an imaginary briefcase and only visits on Fridays.",
            "success": "He accepts the terms and shakes your hand in the corridor.",
            "mild_success": "He agrees, but wants a mileage allowance.",
            "mild_failure": "He reads out the small print he's invented.",
            "failure": "He goes on strike beside your chair, with a placard.",
            "critical_failure": "His placard chant gets stuck in your head and you sing it at a visitor.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "performance_lost": {
                "critical_failure": "-M",
            },
            "sets": {
                "cast": {
                    "wobbles": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "wobbles": "-1",
                },
            },
        },
        {
            "label": "Send him home",
            "description": "Gently. There are people nearby.",
            "critical_success": "He goes home proud that you can manage alone now, and leaves a good luck drawing only you can see.",
            "success": "He understands, and waves all the way down the path.",
            "mild_success": "He goes, taking the long way round your desk.",
            "mild_failure": "He says he'll wait in the car park. All day.",
            "failure": "He says you never needed him anyway, which isn't true.",
            "critical_failure": "He sobs so loudly that you can't hear a word anyone says to you all day.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "wobbles": "-1",
                },
            },
            "failure_sets": {
                "cast": {
                    "wobbles": "-2",
                },
            },
        },
    ],
}
