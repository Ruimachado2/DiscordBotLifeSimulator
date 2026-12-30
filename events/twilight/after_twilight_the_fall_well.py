# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_the_fall [twilight/the_fall.py]: crawl_to_the_phone on a win (in 2 to 8 days)
# --- End of story links ---

# Follows twilight_the_fall, when "crawl_to_the_phone" went well.

EVENT = {
    "id": "after_twilight_the_fall_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "twilight_the_fall",
        "option": "crawl_to_the_phone",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "title": "Steady As You Go",
    "description": "Since your tumble, and your determined crawl to the phone, you've been put down for **a balance class** at the church hall. The instructor is very small, very old and stands on one leg throughout.\n\nThere's a bean bag for everyone.",
    "options": [
        {
            "label": "Give it your all",
            "description": "Heel, toe, bean bag on head.",
            "critical_success": "By the end you can stand on one leg longer than the instructor. She is visibly shaken, and you feel marvellous.",
            "success": "Much steadier. Your knees are grateful.",
            "mild_success": "A bit of wobbling and a bit of progress.",
            "mild_failure": "Your bean bag spends the session on the floor.",
            "failure": "You overreach and come home stiff as a board.",
            "critical_failure": "You topple into the next person and the whole row goes down like skittles.",
            "effects": {"fitness": "+M", "health": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Stay for the biscuits",
            "description": "The social side is the thing.",
            "critical_success": "You meet a whole table of new friends who've all had a tumble and have splendid stories.",
            "success": "Good company and a custard cream.",
            "mild_success": "One nice chat and a lot about hips.",
            "mild_failure": "You're given the seat by the draught.",
            "failure": "You take the last bourbon, which belonged to someone by tradition.",
            "critical_failure": "An argument over the urn gets you all barred for a fortnight.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Say you're perfectly fine",
            "description": "You don't need a bean bag.",
            "critical_success": "You prove it with a little dance that brings the house down, and leave feeling forty.",
            "success": "You've made your point. A pleasant walk home.",
            "mild_success": "You're talked into staying for one exercise.",
            "mild_failure": "You trip on the way out, in front of everyone.",
            "failure": "They don't believe you and sign you up for two terms.",
            "critical_failure": "Your demonstration goes wrong and you spend the afternoon on a bean bag with your foot up.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "checks": {"health": 1},
        },
    ],
}
