# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_eye_chart [waiting_rooms/eye_chart.py]: read_what_you_see on a win (in 2 to 8 days)
# --- End of story links ---

# Follows wait_eye_chart, when "read_what_you_see" went well.

EVENT = {
    "id": "after_wait_eye_chart_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "wait_eye_chart",
        "option": "read_what_you_see",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Test Reader Wanted",
    "description": "Your optician hasn't forgotten how bravely you read her chart, and she's asked you back. She's ordered **a new chart** and wants someone with good eyes to check it before anyone else sees it.\n\nShe's rolled it up very tightly, and it's twitching.",
    "options": [
        {
            "label": "Read every line",
            "description": "Top to very bottom.",
            "critical_success": "The last line says where someone hid an envelope behind the filing cabinet, with your name on it.",
            "success": "You read it all. She pays you for your time.",
            "mild_success": "You get nearly all of it, and a sweet from the jar.",
            "mild_failure": "The letters swap places while you're halfway.",
            "failure": "The bottom line says something personal about your haircut.",
            "critical_failure": "You squint so hard you have a headache for two days.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Suggest friendlier letters",
            "description": "A chart could say nice things.",
            "critical_success": "Her patients leave beaming, and she sends you free frames as a thank you.",
            "success": "It now says WELL DONE at the bottom.",
            "mild_success": "She accepts one smiley face.",
            "mild_failure": "Her patients laugh so much at line three that they can't go on.",
            "failure": "Your suggestion turns out to be rude in Flumpanian.",
            "critical_failure": "The new chart is so upsetting that a man faints, and your name is on it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Peek from across the street",
            "description": "Show off properly.",
            "critical_success": "You read it from the bakery opposite. A crowd gathers, and the baker hands you a bun for the entertainment.",
            "success": "Most of it, from the pavement. Not bad.",
            "mild_success": "You get the big E from very far away.",
            "mild_failure": "You walk into a post on the pavement.",
            "failure": "You're seen peering through windows and have to explain.",
            "critical_failure": "You step backwards for distance and end up in the bakery's cream cakes, which you then buy.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"health": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
