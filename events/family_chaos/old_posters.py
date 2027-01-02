# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_family_old_posters [family_chaos/after_family_old_posters.py]: do_the_pose on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The children find the rock star posters.

EVENT = {
    "id": "family_old_posters",
    "once": True,
    "title": "Is That You?",
    "description": "{child} has found the posters. The hair. The trousers. The pouting face. 'Please,' they say, very quietly, 'tell me nobody at school has seen these.'",
    "weight": 3,
    "conditions": {
        "children": {
            "min": 1,
        },
        "flags": ["signed_rockstar"],
        # Old enough for school (about 7 days a year at this age).
        "not_happened": [
            {
                "event": "rel_baby_question",
                "option": "let_s_have_a_baby",
                "outcome": "win",
                "within_days": 56,
            },
            {"event": "rel_surprise_twins", "within_days": 56},
        ],
    },
    "options": [
        {
            "label": "Do the pose",
            "description": "You can still do it.",
            "critical_failure": "Something in your back clicks badly, mid-pose, in front of their friends.",
            "critical_failure_effects": {"health": -35},
            "failure": "The trousers don't survive.",
            "mild_failure": "They leave the room without a word.",
            "mild_success": "A groan, but a friendly one.",
            "success": "They film it, against their will, and it's a hit.",
            "critical_success": "Their friends think you're the coolest person alive. They're furious and proud.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
        },
        {
            "label": "Promise to burn them",
            "description": "For the family.",
            "critical_failure": "The bonfire draws a crowd of fans.",
            "failure": "You can't do it, and they catch you hiding one.",
            "mild_failure": "You burn the wrong box. It was their drawings.",
            "mild_success": "They're relieved.",
            "success": "A solemn little fire and a hug.",
            "critical_success": "They stop you at the last second and keep one, for them.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
