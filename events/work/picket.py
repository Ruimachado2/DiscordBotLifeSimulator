# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_strike_vote [work/strike_vote.py]: any option (next day)
# --- End of story links ---

# The day after the ballot.

EVENT = {
    "id": "work_picket",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": [
            "has_job",
        ],
    },
    "followup_only": True,
    "title": "The Picket Line",
    "description": "It's drizzling. The strike signs say 'TWO KETTLES' and, on the back of an old one, 'HAPPY 40TH SHARON'.",
    "options": [
        {
            "label": "Stand firm all day",
            "description": "In the rain.",
            "critical_success": "Three kettles, a rise and your name on a plaque.",
            "success": "Total victory. Two kettles and a pay rise.",
            "mild_success": "The second kettle returns, but your socks are soaked.",
            "mild_failure": "A deal: one kettle and a small hot water boiler.",
            "failure": "Head office waits until you give up. They have a kettle.",
            "critical_failure": "You're the only one who turned up, and it's photographed by head office.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
                "health": "-XS",
            },
            "checks": {
                "fitness": 1,
            },
            "sets": {
                "income": "+1",
            },
            "performance_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Organise bacon rolls",
            "description": "People fight better after food.",
            "critical_success": "The rolls make the local news and head office surrenders.",
            "success": "The boss comes out for a roll and gives in with his mouth full.",
            "mild_success": "Spirits lift and the kettle is promised.",
            "mild_failure": "The rolls are popular, the strike less so.",
            "failure": "You run out after three rolls. There are thirty of you.",
            "critical_failure": "The van catches fire, then the placards.",
            "effects": {
                "money": "-S",
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Sneak in the back and work",
            "description": "You have a deadline.",
            "critical_success": "You clear your desk and the boss's, and get a bonus.",
            "success": "You clear your whole desk, unnoticed.",
            "mild_success": "A productive, lonely day.",
            "mild_failure": "You work alone with no kettle at all.",
            "failure": "You get in. So does a photographer.",
            "critical_failure": "You're caught in the bin store dressed as a delivery driver.",
            "effects": {
                "job_performance": "+M",
                "social": "-M",
            },
            "performance_lost": {
                "critical_failure": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "conduct": "shifty",
        },
    ],
}
