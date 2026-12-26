# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_professional_apologiser [weird_jobs/professional_apologiser.py]: apologise_with_great_sincerity, write_a_beautiful_letter on a win (in 3 to 9 days)
# --- End of story links ---

# Follows apologising to Gwen (job_professional_apologiser).

EVENT = {
    "id": "job_gwen_and_the_swan",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Now the Swan Would Like One",
    "description": "Gwen rings. She was very pleased with your apology. Unfortunately the swan has heard about it. It has been standing on her front path since Friday, and it feels that if anyone is owed one, it is the swan.",
    "after": [
        {
            "event": "job_professional_apologiser",
            "option": "apologise_with_great_sincerity",
            "outcome": "win",
            "in_days": [3, 9],
        },
        {
            "event": "job_professional_apologiser",
            "option": "write_a_beautiful_letter",
            "outcome": "win",
            "in_days": [3, 9],
        },
    ],
    "options": [
        {
            "label": "Apologise to the swan",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "admin_jury_duty_swan"}],
                        "not_happened": [
                            {
                                "event": "admin_jury_duty_swan",
                                "option": "try_to_get_out_of_jury_duty",
                            }
                        ],
                    },
                    "success": "You know this swan. It wore a tiny wig when you did jury duty. It hears you out as one court regular to another, and leaves. Gwen pays you from the biscuit tin.",
                    "failure": "It's the swan from the dock, and it never forgets a juror. It tells you this at length, with its wings.",
                }
            ],
            "description": "Professionally. It'll know if you're not.",
            "critical_success": "The swan accepts with a bow so deep that Gwen films it. She pays you double and the swan gives you a feather.",
            "success": "The swan hears you out, thinks about it and leaves. Gwen pays you from the biscuit tin.",
            "mild_success": "It leaves the path but stays on the lawn.",
            "mild_failure": "You are not told what you're apologising for, and it shows.",
            "failure": "The swan does not accept. It tells you this at length, with its wings.",
            "critical_failure": "You say 'duck' by mistake. It follows you home.",
            "effects": {"money": "+S", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"health": "-S", "stress": "+XS"},
        },
        {
            "label": "Ask Gwen what actually happened",
            "description": "Somebody has to know.",
            "critical_success": "Gwen tells you the whole swan story. It is the best thing you have ever heard and you are sworn never to repeat it.",
            "success": "She tells you half. It's enough to get the swan an apology from the right man.",
            "mild_success": "She says it began at a wedding and then stops.",
            "mild_failure": "She says you're not cleared for it.",
            "failure": "The swan hears you asking and takes it as taking sides.",
            "critical_failure": "Gwen tells you, and now the swan knows that you know.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you only do people",
            "description": "It's on your leaflet.",
            "critical_success": "The swan respects a clear policy and goes to find a solicitor.",
            "success": "Gwen says fair enough and posts you a slice of cake.",
            "mild_success": "The swan reads your leaflet for a long time.",
            "mild_failure": "Gwen says you apologised quickly enough for money.",
            "failure": "The swan waits outside your own door instead.",
            "critical_failure": "The swan has a friend who does apologise to swans, and they're taking all your clients.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"social": "-S"},
        },
    ],
}
