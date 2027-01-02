# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ambition_family_made [ambitions/after_ambition_family_made.py]: say_you_re_too_busy on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The family they wanted: what it's like (fulfilled_family).

EVENT = {
    "id": "ambition_family_made",
    "weight": 3,
    "once": True,
    "conditions": {"flags": ["fulfilled_family"]},
    "title": "The Photograph",
    "description": "The photographer in the high street window wants a **proper family** for the display, and he's heard you're the expert. He has a velvet chair, a painted waterfall and very little patience.",
    "options": [
        {
            "label": "Gather everyone and pose",
            "description": "Sunday best.",
            "critical_success": "It's perfect. Strangers stop at the window and go a bit quiet. You get the big print free.",
            "success": "A lovely picture. It sits in the window all year and people mention it.",
            "mild_success": "Somebody has their eyes shut, but it's the right somebody.",
            "mild_failure": "Everyone argues about the chair, and the picture shows it.",
            "failure": "The waterfall falls on you. He photographs that too.",
            "critical_failure": "The window shows you all shouting, four feet tall, until spring.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Take your own, at home",
            "description": "No velvet.",
            "critical_success": "The kettle's in it and someone's laughing. It's the best thing you own.",
            "success": "It's crooked and lovely.",
            "mild_success": "Half a head is missing. It goes on the fridge anyway.",
            "mild_failure": "Your thumb is the star of it.",
            "failure": "The timer goes off while you're all falling over the dog that isn't yours.",
            "critical_failure": "The camera goes in the washing-up, with every picture on it.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Say you're too busy",
            "description": "It's only a window.",
            "critical_success": "He puts up a picture of a very large marrow, and thanks you for the idea. It wins a prize, and he splits it.",
            "success": "He finds another family. You have a quiet afternoon.",
            "mild_success": "He sulks, briefly. You nap.",
            "mild_failure": "He takes your picture anyway, from behind the bins.",
            "failure": "He tells the high street you're too shy for cameras, and the high street tries to help.",
            "critical_failure": "He fills the window with a drawing of you from memory.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
