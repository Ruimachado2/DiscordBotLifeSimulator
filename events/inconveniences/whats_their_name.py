# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   small_wrong_name_wedding [inconveniences/wrong_name_wedding.py]: any option (in 10 to 30 days)
# --- End of story links ---

# A face with no name.

EVENT = {
    "id": "small_whats_their_name",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "weight": 1.5,
    "title": "Lovely to See You!",
    "description": "Someone greets you like an old friend and asks after your knee. You have never seen them before in your life. Your companion is waiting to be introduced.",
    "options": [
        {
            "label": "Call them 'mate'",
            "description": "Safe. Probably.",
            "critical_failure": "You call them 'mate', then 'chief', then 'Mum'. They leave, offended.",
            "failure": "'You don't remember me, do you?' You don't.",
            "mild_failure": "'Mate' does not work, three times.",
            "mild_success": "You get through it on 'mate' and nodding.",
            "success": "Smooth. They never suspect.",
            "critical_success": "They're so delighted to be your mate they buy the coffees.",
            "effects": {
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Make them introduce themselves",
            "description": "'Introduce yourself to my friend!'",
            "critical_failure": "'But you named a goldfish after me,' they say. In front of everyone.",
            "failure": "They say, 'No, you do it.' Silence.",
            "mild_failure": "They give a nickname, which helps nobody.",
            "mild_success": "They mumble a name. You catch most of it.",
            "success": "They give their full name. You're free.",
            "critical_success": "They hand out business cards. You frame yours.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
        },
        {
            "label": "Fake a phone call and flee",
            "description": "Very important. Goodbye.",
            "critical_failure": "Your phone rings while you're talking on it. They watch you the whole time.",
            "failure": "You back into a bin while saying 'yes, the figures'.",
            "mild_failure": "You escape, waving, in the wrong direction.",
            "mild_success": "You get away, more or less.",
            "success": "Flawless. They even hold the door.",
            "critical_success": "So convincing that they tell people you're very important now.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "conduct": "shifty",
        },
    ],
}
