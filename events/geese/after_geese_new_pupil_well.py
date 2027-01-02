# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_new_pupil [geese/new_pupil.py]: copy_its_homework on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_new_pupil, when "copy_its_homework" went well.

EVENT = {
    "id": "after_geese_new_pupil_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_new_pupil",
        "option": "copy_its_homework",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Returning the Favour",
    "description": "Copying the new goose's homework went well for you, and it hasn't forgotten that you owe it one. It slides its exercise book across the desk: the subject is **human customs**, and it wants to copy yours.",
    "options": [
        {
            "label": "Let it copy",
            "description": "A fair swap.",
            "critical_success": "You both get top marks and the goose teaches you the secret honk for 'friend'.",
            "success": "A tidy exchange. Everyone passes.",
            "mild_success": "It even copies the parts you crossed out.",
            "mild_failure": "The teacher sees the same ink spots on both books.",
            "failure": "The goose copies your name as well.",
            "critical_failure": "You both have to stay behind after school, and the goose says it's all your fault.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Explain it properly",
            "description": "Teach, don't just share.",
            "critical_success": "You explain queueing so well that the goose is awed and you finally understand it yourself.",
            "success": "It gets it, and so do you.",
            "mild_success": "It grasps most of it, except sandwiches.",
            "mild_failure": "It disagrees with every custom.",
            "failure": "You can't explain why people shake hands.",
            "critical_failure": "It tells its family that your explanation was an insult to all birds.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Feed it nonsense",
            "description": "Tell it humans greet by barking.",
            "critical_success": "It barks at the headteacher, who barks back. It becomes the class custom and you're a legend.",
            "success": "The goose writes it all down. You can barely breathe for laughing.",
            "mild_success": "It's funny for a while.",
            "mild_failure": "It checks with the teacher.",
            "failure": "It sees the joke at once and is not amused.",
            "critical_failure": "It works out the joke mid-assembly and chases you round the hall.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "selfish",
            "standing": {
                "success": {"geese": "-1"},
                "mild_failure": {"geese": "-1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
    ],
}
