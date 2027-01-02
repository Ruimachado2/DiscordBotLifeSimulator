# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_seventeen_poles [camping/seventeen_poles.py]: wing_it on high success (in 4 to 12 days)
# --- End of story links ---

# Five Spare Poles

EVENT = {
    "id": "camp_five_spare_poles",
    "after": {
        "event": "camp_seventeen_poles",
        "option": "wing_it",
        "outcome": "success",
        "in_days": [4, 12],
    },
    "once": True,
    "title": "Five Spare Poles",
    "description": "The person who lent you that tent has been in touch. They've put it up in the garden and it's lying flat. 'Were there,' they ask, 'any poles left over?'",
    "options": [
        {
            "label": "Hand them over and help",
            "conduct": "honest",
            "description": "Five poles, one apology.",
            "critical_success": "With all seventeen poles in, it turns out to be a huge party tent. They're so thrilled that they give you the little one.",
            "success": "You put it up together properly and it looks like a different tent. It is one, really.",
            "mild_success": "Four go in. The fifth remains a mystery.",
            "mild_failure": "It stands up with you inside and no way out.",
            "failure": "You bend one getting it in.",
            "critical_failure": "The whole thing springs apart and takes their bird table with it. You replace the table.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "intelligence": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Say the poles are spares",
            "description": "Tents always come with spares.",
            "critical_success": "They're so reassured that they tell you to keep them, and the tent, and the flask.",
            "success": "They accept this. The tent is used as a ground sheet and everyone's happy.",
            "mild_success": "They accept it, slowly.",
            "mild_failure": "They have the instructions out. Page one lists no spares.",
            "failure": "They tell everyone you lost their poles, while you're holding them.",
            "critical_failure": "The tent collapses on their mum mid-phone call.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Post them in a long parcel",
            "description": "Distance is kind.",
            "critical_success": "The woman at the post office likes your wrapping so much that she sends it for free.",
            "success": "Off they go. A happy photo of an upright tent comes back.",
            "mild_success": "Four arrive. One is still touring the sorting office.",
            "mild_failure": "The postage costs more than you'd think for five sticks.",
            "failure": "The parcel comes back marked TOO POINTY.",
            "critical_failure": "A pole goes through the counter glass, and you pay for it.",
            "effects": {
                "stress": "-S",
            },
            "money_lost": {
                "mild_failure": "-XS",
                "critical_failure": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
