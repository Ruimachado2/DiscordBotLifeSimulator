# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_pencil_case_inspection [school/pencil_case_inspection.py]: claim_it_is_an_art_project on a win (in 2 to 8 days)
# May book:
#   then_school_pencil_case_inspection [school/then_school_pencil_case_inspection.py]: admit_it_was_just_a_mess on a win (in 2 to 8 days)
# --- End of story links ---

# Follows school_pencil_case_inspection, when "claim_it_is_an_art_project" went well.

EVENT = {
    "id": "after_school_pencil_case_inspection",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "school_pencil_case_inspection",
        "option": "claim_it_is_an_art_project",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "The Young Artist",
    "description": "You told Mrs Pettigrew your pencil case was art and **got away with it**. Now the school would like a second piece for the open evening.",
    "options": [
        {
            "label": "Make something ambitious",
            "description": "A conker is only the beginning.",
            "critical_success": "Parents queue to admire it, and one offers real money to take it home.",
            "success": "It draws a thoughtful crowd.",
            "mild_success": "It stands up for most of the evening.",
            "mild_failure": "A visiting toddler eats part of it.",
            "failure": "It is mistaken for the bin.",
            "critical_failure": "It collapses onto the head teacher's shoes.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Submit an empty pencil case",
            "description": "Call it 'Absence'.",
            "critical_success": "It is hailed as daring, and you give a short speech to real applause.",
            "success": "The art teacher strokes her chin for a full minute.",
            "mild_success": "Somebody puts a pen in it, and you call that interaction.",
            "mild_failure": "A parent asks if it's lost property.",
            "failure": "It is taken to lost property.",
            "critical_failure": "You are made to fill it, in public, with a list of what's missing.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "shifty",
        },
        {
            "label": "Admit it was just a mess",
            "description": "Come clean before it goes further.",
            "critical_success": "Mrs Pettigrew is so charmed by your honesty that she gives you a brand new, fully stocked case.",
            "success": "She nods, and respects you for it.",
            "mild_success": "She says she knew, and smiles.",
            "mild_failure": "She says it was still art, and you must do another.",
            "failure": "You are given a lecture on tidiness.",
            "critical_failure": "Every bag you own is inspected, weekly.",
            "effects": {"stress": "-M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
