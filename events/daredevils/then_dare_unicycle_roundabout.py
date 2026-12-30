# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_dare_unicycle_roundabout [daredevils/after_dare_unicycle_roundabout.py]: teach_someone_else_to_ride on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_dare_unicycle_roundabout, when "teach_someone_else_to_ride" went badly.

EVENT = {
    "id": "then_dare_unicycle_roundabout",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_dare_unicycle_roundabout",
        "option": "teach_someone_else_to_ride",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Lesson Two",
    "description": "Your **unicycle lesson** was not a great success. All the same, your pupil has turned up again, wearing three cushions, and would like another go.",
    "options": [
        {
            "label": "Start from the very basics",
            "description": "Hold the lamp post. Breathe.",
            "critical_success": "It clicks. They ride a full circle, burst into tears and buy you the biggest ice cream in town.",
            "success": "A few steady yards. You're both thrilled.",
            "mild_success": "They can sit on it now.",
            "mild_failure": "They won't let go of your ear.",
            "failure": "You both go down in a heap.",
            "critical_failure": "They fall on your foot with all the weight of three cushions.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "conduct": "kind",
        },
        {
            "label": "Push and let go",
            "description": "The old way.",
            "critical_success": "They sail off perfectly, shouting your name with joy. You're a genius.",
            "success": "They wobble, then get it.",
            "mild_success": "Five yards, then a soft landing.",
            "mild_failure": "They land in a bush and sulk.",
            "failure": "They sail straight into the bins.",
            "critical_failure": "They career through a neighbour's washing and you're paying for the sheets.",
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Suggest two wheels",
            "description": "Honesty is kind.",
            "critical_success": "They take up a tandem with joy and insist you have the first ride, with a picnic.",
            "success": "They're relieved to hear it.",
            "mild_success": "They agree to think about it.",
            "mild_failure": "They look dreadfully hurt.",
            "failure": "They say you just want to be the only unicyclist.",
            "critical_failure": "They ride off to prove you wrong and ride straight into you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
        },
    ],
}
