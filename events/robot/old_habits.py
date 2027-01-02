# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   robot_original_parts [robot/original_parts.py]: any option except put_the_box_in_the_loft on a win (in 4 to 12 days)
# --- End of story links ---

# Human again, but some settings were kept.

EVENT = {
    "id": "robot_old_habits",
    "title": "Some Settings Were Kept",
    "conditions": {"form": "human"},
    "after": [
        {
            "event": "robot_original_parts",
            "option": "put_yourself_back_together",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "robot_original_parts",
            "option": "get_big_sue_to_do_it",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "robot_original_parts",
            "option": "wish_on_the_spleen",
            "outcome": "win",
            "in_days": [4, 12],
        },
    ],
    "once": True,
    "description": "You've been flesh and blood again for days. But this morning somebody asked how you were, and you said, 'Operating normally,' and went 'ding'.",
    "options": [
        {
            "label": "Practise small talk",
            "description": "'Mild, isn't it?'",
            "critical_success": "You're so good at it that you're trapped on a doorstep for an hour, delighted.",
            "success": "'Can't complain,' you say, and complain for ten minutes. You're cured.",
            "mild_success": "You manage a whole minute about buses.",
            "mild_failure": "You do well until they ask you something back.",
            "failure": "You say 'mild' during a hailstorm.",
            "critical_failure": "You give the temperature to four decimal places. They move away and get off the bus early.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"social": "-S"},
            "difficulty": "easy",
        },
        {
            "label": "Enjoy the 'ding'",
            "description": "It's rather nice, really.",
            "critical_success": "Somebody dings back across a crowded shop. You never find out who, and you smile for a week.",
            "success": "You ding when you're happy. People have started trying to set it off.",
            "mild_success": "You save it for special occasions.",
            "mild_failure": "It stops as soon as you start to like it.",
            "failure": "People keep coming to see if the microwave has finished.",
            "critical_failure": "You ding all through a two-minute silence.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Thank the kettle",
            "description": "It was good to you.",
            "critical_success": "It makes you the best cup of tea of your life and won't say another word about it.",
            "success": "It clicks off, and you could swear that it says 'any time, dear'.",
            "mild_success": "It boils a little faster than it should.",
            "mild_failure": "It's just a kettle now, or it's being tactful.",
            "failure": "You wait for an answer and burn your hand.",
            "critical_failure": "You thank the wrong kettle, in a shop, for some time.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
            "conduct": "kind",
            "sets": {"rep": {"appliances": "+1"}},
        },
    ],
}
