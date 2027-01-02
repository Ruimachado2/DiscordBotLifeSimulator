# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_admin_passport_photo_smile [bureaucracy/after_admin_passport_photo_smile.py]: coach_them_in_neutrality on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_admin_passport_photo_smile, when "coach_them_in_neutrality" went well.

EVENT = {
    "id": "then_admin_passport_photo_smile",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_admin_passport_photo_smile",
        "option": "coach_them_in_neutrality",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Unbothered",
    "description": "Your **lesson in keeping a blank face** got that photo accepted. Now the Little Bracing bowls club has heard, and wants its team photograph to look completely, frighteningly calm and serious.",
    "options": [
        {
            "label": "Run a proper practice",
            "key": "run_a_proper_drill",
            "description": "Faces down, then up, on the whistle.",
            "critical_success": "The photograph is so calm that other clubs give up as soon as they see it. They make you honorary captain and collect money for you.",
            "success": "A fine, serious picture. They're delighted.",
            "mild_success": "Most of them look serious. One looks asleep.",
            "mild_failure": "They keep asking if they're doing it right.",
            "failure": "The whistle sets them all off giggling.",
            "critical_failure": "One holds it so long that he needs a sit down and blames you.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Tell them something dull",
            "description": "A long account of your bus timetable.",
            "critical_success": "They're so bored that they stand perfectly still. The camera clicks. It's a masterpiece.",
            "success": "Everyone's eyes go blank with boredom. Job done.",
            "mild_success": "It works on everyone but the treasurer.",
            "mild_failure": "They find the timetable fascinating.",
            "failure": "Two of them nod off.",
            "critical_failure": "They're so bored they go home.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Let them smile",
            "description": "Break a rule, just once.",
            "critical_success": "The happiest team photo ever taken. It goes on the front of the newsletter and they buy you tea for life.",
            "success": "A warm, silly picture that they all love.",
            "mild_success": "Some smile, some don't, which is just like them.",
            "mild_failure": "They can't agree on whether smiling is allowed.",
            "failure": "One smiles so hard it looks like a threat.",
            "critical_failure": "The club splits into two sides over it, loudly.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
    ],
}
