# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_family_quills_baby [family_chaos/after_family_quills_baby.py]: knit_armour_for_the_whole_family on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The baby takes after a quilled parent.

EVENT = {
    "id": "family_quills_baby",
    "title": "Takes After You",
    "description": "{child} has sneezed and come out in quills, just like yours. Somebody at the clinic said 'aww', then 'ow'.",
    "weight": 3,
    "conditions": {
        "children": {
            "min": 1,
        },
        "flags": ["mut_quills"],
    },
    "options": [
        {
            "label": "Teach them to lie flat",
            "description": "Calm thoughts, smooth quills.",
            "critical_failure": "You both lose your tempers and pin the curtains to each other.",
            "failure": "Your own quills go up while you explain.",
            "mild_failure": "They lie flat until anyone says 'bath'.",
            "mild_success": "A bit of progress, and few holes.",
            "success": "By teatime you're both smooth and very proud.",
            "critical_success": "They master it better than you ever have, and show you how.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Knit armour for the whole family",
            "description": "Thick wool. Very thick.",
            "critical_failure": "You knit yourself to the chair.",
            "failure": "Every needle snags. So does the cat next door.",
            "mild_failure": "One sleeve, two holes.",
            "mild_success": "A passable cardigan that only itches.",
            "success": "Cosy, quill-proof and rather smart.",
            "critical_success": "Other parents want the pattern.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
