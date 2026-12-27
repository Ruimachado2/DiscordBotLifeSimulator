# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_jogger_lesson [the_park/jogger_lesson.py]: teach_him_to_walk on a win (in 5 to 14 days)
# --- End of story links ---

# The Slow Club

EVENT = {
    "id": "park_walking_club",
    "title": "The Slow Club",
    "description": "The jogger in the headband has started a walking club, and it's your fault. Six former joggers are waiting by the gates, itching to go. They want the founder of slowness to lead them.",
    "after": {
        "event": "park_jogger_lesson",
        "option": "teach_him_to_walk",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Lead at a gentle pace",
            "description": "Set an example.",
            "critical_success": "Nobody has ever walked so slowly. A heron joins. It's the talk of the park.",
            "success": "A very pleasant mile. Two of them notice a tree.",
            "mild_success": "Only one breaks into a trot.",
            "mild_failure": "They tread on your heels the whole way.",
            "failure": "They overtake you and vote for a new founder.",
            "critical_failure": "They set off like a stampede with you somewhere underneath.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Give a talk on looking about",
            "description": "Stillness, part two.",
            "critical_success": "Six grown joggers weep at a conker.",
            "success": "They listen, and only jog on the spot a little.",
            "mild_success": "They take notes while stretching.",
            "mild_failure": "They ask what your split times are.",
            "failure": "They've gone before your second point.",
            "critical_failure": "You point at a swan and it takes against the whole club.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
        {
            "label": "Wave them off from a bench",
            "description": "Very slow indeed.",
            "critical_success": "They admire your stillness so much that they sit down too, and someone has brought cake.",
            "success": "Off they go. You have a lovely sit.",
            "mild_success": "They circle the bench at a brisk walk.",
            "mild_failure": "They think you've given up.",
            "failure": "They jog on the spot around you until dusk.",
            "critical_failure": "They carry you, bench and all.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
