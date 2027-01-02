# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_hench_dispute [demon/hench_dispute.py]: hold_a_mischief_contest on a win (in 2 to 8 days)
# --- End of story links ---

# Follows demon_hench_dispute, when "hold_a_mischief_contest" went well.

EVENT = {
    "id": "after_demon_hench_dispute",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "demon_hench_dispute",
        "option": "hold_a_mischief_contest",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["demon_haunting", "has_henchperson"]},
    "title": "The Prank That Went Professional",
    "description": "That **mischief contest** you held between Pib and your henchperson ended with honour satisfied. Somebody filmed it. A man with a tiny clipboard now wants to book the act for a children's party, and says you're the agent.",
    "options": [
        {
            "label": "Negotiate a fee",
            "description": "Ten per cent for you.",
            "critical_success": "You get a splendid fee, and three kinds of jelly as you asked. The party is a triumph.",
            "success": "A tidy fee, a happy party and only one collapsed gazebo.",
            "mild_success": "You agree a small fee, and most of it survives the afternoon.",
            "mild_failure": "You agree to be paid in balloons.",
            "failure": "The pranks land on the parents and nobody pays.",
            "critical_failure": "The cake explodes and the bill comes to you.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Do it for free",
            "description": "It's for the children.",
            "critical_success": "The children say it's the best day of their lives, and the street talks about you fondly for weeks.",
            "success": "Forty delighted children and a slice of cake for you.",
            "mild_success": "A decent show, though the socks routine runs long.",
            "mild_failure": "The children shout rude things at you.",
            "failure": "A small guest out-pranks everybody and takes your shoes.",
            "critical_failure": "The party ends in custard, and every parent looks at you.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Turn him down",
            "description": "Some arts are private.",
            "critical_success": "He offers you a cancellation fee just to go away politely. Remarkable.",
            "success": "He nods, folds his tiny clipboard and goes.",
            "mild_success": "He goes, after leaving nine leaflets.",
            "mild_failure": "He keeps ringing the bell.",
            "failure": "He books a rival act that does an unflattering impression of you.",
            "critical_failure": "The contestants go without you and put your name on the damage.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
