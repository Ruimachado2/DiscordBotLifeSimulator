# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_cook_she_knows [cast/cook_she_knows.py]: bake_one_with_butter_right_now on a big win (in 5 to 12 days)
# --- End of story links ---

# Follows baking a butter crumble for the cook on the spot.

EVENT = {
    "id": "cast_cook_dinner_line",
    "title": "Seconds, Please",
    "description": "{cook} took your butter crumble to her Friday dinner club and it was gone in four minutes. She wants another, and she wants you to serve it.",
    "after": {
        "event": "cast_cook_she_knows",
        "option": "bake_one_with_butter_right_now",
        "outcome": "big_win",
        "in_days": [5, 12],
    },
    "once": True,
    "conditions": {"cast": {"cook": "met"}},
    "options": [
        {
            "label": "Put on a spare apron",
            "key": "put_on_a_spare_tabard",
            "description": "Serve it her way.",
            "critical_success": "Not a crumb is left and nobody complains. She says you may keep the apron.",
            "success": "You serve forty bowls and every one is full.",
            "mild_success": "Your portions get smaller towards the end.",
            "mild_failure": "You give people a second bowl before everyone has had a first.",
            "failure": "The custard goes down your front.",
            "critical_failure": "You drop the whole tray and she makes you mop in silence.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"cook": "+1"}},
        },
        {
            "label": "Bake a double batch",
            "description": "Nobody goes without.",
            "critical_success": "Both are perfect. A grateful club passes the hat round for you.",
            "success": "Two golden tops. She can't find a thing to say.",
            "mild_success": "One is lovely and one is fine.",
            "mild_failure": "The second one is a bit flat.",
            "failure": "Your oven only does one side.",
            "critical_failure": "You run out of butter and the word margarine is spoken aloud.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
        {
            "label": "Just bring the crumble",
            "description": "And leave before the washing up.",
            "critical_success": "She walks you to the door with a second pudding for your trouble.",
            "success": "A clean getaway and a happy dinner club.",
            "mild_success": "You're handed one spoon to dry.",
            "mild_failure": "You're caught at the gate.",
            "failure": "You dry up until teatime.",
            "critical_failure": "You leave with the wrong dish and she comes round for it, very early.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
