# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_backflip_boast [daredevils/backflip_boast.py]: do_a_forward_roll_and_call_it_a_backflip on a win (in 2 to 8 days)
# --- End of story links ---

# Follows dare_backflip_boast, when "do_a_forward_roll_and_call_it_a_backflip" went well.

EVENT = {
    "id": "after_dare_backflip_boast_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_backflip_boast",
        "option": "do_a_forward_roll_and_call_it_a_backflip",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Forward Roll School",
    "description": "Your confident forward roll made an impression. At the next party, someone who's just boasted they can do **a cartwheel** looks across at you in pure panic.",
    "options": [
        {
            "label": "Coach them quietly",
            "description": "In the kitchen, now",
            "critical_success": "Your pupil delivers a glorious sideways shuffle and a huge bow. You're both heroes.",
            "success": "They fake it beautifully.",
            "mild_success": "It's not a cartwheel, but people are kind.",
            "mild_failure": "They forget the plan halfway.",
            "failure": "They kick over the dip.",
            "critical_failure": "They go through the drinks table and point at you as their trainer.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Start a chant",
            "description": "Get the room on their side",
            "critical_success": "The chant is so loud that nobody notices what they actually do. The night is legendary.",
            "success": "Everyone cheers a sort of hop.",
            "mild_success": "A thin chant, but it helps.",
            "mild_failure": "You chant alone.",
            "failure": "The chant turns to them wanting your backflip.",
            "critical_failure": "The whole room demands you both flip at once, and you both land on the cat basket.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Admit you only rolled",
            "description": "Set them free",
            "critical_success": "After your confession, everybody starts owning up. People admit all sorts and it's the best talk of the year.",
            "success": "Everyone laughs, and they're let off.",
            "mild_success": "They're grateful. A few people feel cheated.",
            "mild_failure": "Someone calls you a fraud.",
            "failure": "The clip of your old roll is played on repeat.",
            "critical_failure": "The host demands a demonstration of both and you pull something.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "conduct": "honest",
        },
    ],
}
