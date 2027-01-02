# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_out_of_office_reply [work/out_of_office_reply.py]: blame_the_it_department on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows work_out_of_office_reply, when "blame_the_it_department" went badly.

EVENT = {
    "id": "after_work_out_of_office_reply",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_out_of_office_reply",
        "option": "blame_the_it_department",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "IT Calls in a Favour",
    "description": "IT proved that **you typed that out of office yourself**, and they haven't forgotten who got the blame. The message arrives: 'You owe us. Our quiz team needs one more person. Tonight.'",
    "options": [
        {
            "label": "Join the quiz team",
            "description": "Pay your debt.",
            "critical_success": "You answer the final question on lighthouses and win the whole pot.",
            "success": "A solid evening and a share of the winnings.",
            "mild_success": "You get one answer right, about crisps.",
            "mild_failure": "You argue with them about the capital of somewhere.",
            "failure": "You're caught looking at your phone. They have the logs.",
            "critical_failure": "Your wrong answer costs the trophy, and they set your ringtone to a honk for ever.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Send a tray of cakes",
            "description": "Buy your freedom.",
            "critical_success": "The cakes are so good they forgive everything and do all your passwords for life.",
            "success": "Debt paid. Crumbs everywhere.",
            "mild_success": "They accept, pending a second tray.",
            "mild_failure": "They check the cakes for your logs.",
            "failure": "The icing gets into a keyboard.",
            "critical_failure": "They trace the cakes to a shop, and you said you'd baked them.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Say your reply is automatic",
            "description": "'I am away and intend to stay away.'",
            "critical_success": "They laugh so much that all is forgiven, and they collect money for your holiday.",
            "success": "They enjoy the joke. You're free to go.",
            "mild_success": "They give you until next week.",
            "mild_failure": "They trace you to your sofa.",
            "failure": "They arrive with the quiz sheet.",
            "critical_failure": "They reply to everyone you've ever emailed, with the beach picture.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
