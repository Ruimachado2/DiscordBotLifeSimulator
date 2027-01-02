# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_restructure_rumour [work/restructure_rumour.py]: any option (in 2 days)
# --- End of story links ---

# Part two: promotion, pay cut or the door.

EVENT = {
    "id": "work_restructure_interview",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": [
            "has_job",
        ],
    },
    "after": {
        "event": "work_restructure_rumour",
        "in_days": 2,
    },
    "title": "Apply for Your Own Job",
    "description": "You sit across a table from the company's adviser and a plate with one biscuit. 'So,' she says, 'why should you have the job you already have?'",
    "options": [
        {
            "label": "Aim higher",
            "description": "Apply for the job above yours.",
            "critical_success": "Promoted twice by accident, and nobody dares correct it.",
            "success": "Promoted. Your new chair has arms.",
            "mild_success": "You get half a promotion: the title and some of the money.",
            "mild_failure": "Not that job. Yours, on less money.",
            "failure": "Too bold. You don't get it, and your own job comes back with less money.",
            "critical_failure": "You get your boss's name wrong, to your boss. You're escorted out with your plant.",
            "effects": {
                "happiness": "+L",
                "stress": "+M",
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "difficulty": "hard",
            "checks": {
                "job_performance": 1,
                "intelligence": 1,
            },
            "sets": {
                "income": "+5",
            },
            "failure_sets": {
                "income": "-3",
            },
            "critical_failure_sets": {
                "income": 0,
            },
        },
        {
            "label": "Defend your own desk",
            "description": "Steady and honest.",
            "critical_success": "They rebuild the department around you.",
            "success": "You keep your job, with a small rise for the trouble.",
            "mild_success": "You keep your job and most of your desk.",
            "mild_failure": "You keep a job, not quite yours, for slightly less.",
            "failure": "Your desk goes, and some of your pay with it.",
            "critical_failure_effects": {"happiness": -30, "stress": 30},
            "critical_failure": "You cry, then they cry, then the job is gone anyway.",
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "checks": {
                "job_performance": 1,
            },
            "sets": {
                "income": "+1",
            },
            "failure_sets": {
                "income": "-2",
            },
            "critical_failure_sets": {
                "income": 0,
            },
        },
        {
            "label": "Offer to leave, for money",
            "key": "take_voluntary_redundancy",
            "description": "Leave before they make you.",
            "critical_success": "They overpay you and refuse to take it back.",
            "success": "A very good payment. You skip to the car park.",
            "mild_success": "A fair sum and a decent cake.",
            "mild_failure": "A modest cheque and a card signed by people you don't know.",
            "failure": "You leave with less than you hoped.",
            "critical_failure": "The paperwork is so wrong that you leave with nothing but a lanyard.",
            "effects": {
                "stress": "-M",
            },
            "money_gained": {
                "failure": "+S",
                "mild_failure": "+M",
                "mild_success": "+L",
                "success": "+XL",
                "critical_success": "+XXL",
            },
            "choice_sets": {
                "income": 0,
            },
        },
        {
            "label": "Tell them what you really think",
            "description": "All of it.",
            "critical_success": "The adviser loses her job instead. You get a rise and the biscuit.",
            "success": "Your honesty is so refreshing they give you a rise.",
            "mild_success": "They're too startled to do anything but keep you.",
            "mild_failure": "You keep the job, but your pay is 'being looked at', and it goes down.",
            "failure": "They listen, take notes and take a slice of your pay.",
            "critical_failure": "You're removed by a man called Clive. Your job stays behind.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "checks": {
                "social": 1,
            },
            "sets": {
                "income": "+2",
            },
            "failure_sets": {
                "income": "-3",
            },
            "critical_failure_sets": {
                "income": 0,
            },
        },
    ],
}
