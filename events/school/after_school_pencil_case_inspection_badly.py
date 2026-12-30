# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_pencil_case_inspection [school/pencil_case_inspection.py]: claim_it_is_an_art_project on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows school_pencil_case_inspection, when "claim_it_is_an_art_project" went badly.

EVENT = {
    "id": "after_school_pencil_case_inspection_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "school_pencil_case_inspection",
        "option": "claim_it_is_an_art_project",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "The Sandwich Matures",
    "description": "Your claim that your pencil case was art did not convince Mrs Pettigrew, and in all the fuss **the sandwich stayed in there**. It has now turned a rich green, with a sort of fur.\n\nThe science fair is this week.",
    "options": [
        {
            "label": "Enter it in the science fair",
            "description": "If it isn't art, it's research.",
            "critical_success": "The judges call it the most thorough study of mould they've seen. You win a book token and your dignity.",
            "success": "A rosette. Mrs Pettigrew looks at it for a very long time.",
            "mild_success": "Highly commended, mostly for bravery.",
            "mild_failure": "The judges like it, but want notes. You invent some that night.",
            "failure": "It's disqualified as a lunch.",
            "critical_failure": "It escapes its lid on the judging table and the sports hall is closed until Monday.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Give it a proper burial",
            "description": "Some things must end.",
            "critical_success": "A dignified ceremony by the bike sheds. Several mourners attend, and two become friends for life.",
            "success": "Into the bin with full honours. The pencil case smells almost normal.",
            "mild_success": "It's gone, but the conker is never the same.",
            "mild_failure": "You bin it, pencil case and all, and have to carry your biro in your sock.",
            "failure": "The caretaker catches you digging and makes you fill in the hole and three others.",
            "critical_failure": "It comes back in your bag. You don't know how. You don't ask.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Clean the whole case",
            "description": "A new, tidy you.",
            "critical_success": "It gleams. Mrs Pettigrew holds it up to the class as an example, and you feel strangely proud.",
            "success": "Clean, sorted and smelling of soap. You could get used to this.",
            "mild_success": "Clean enough, if you don't open the side pocket.",
            "mild_failure": "You scrub for an hour and find a second, older sandwich underneath.",
            "failure": "The zip breaks halfway through and the lot goes down the plughole.",
            "critical_failure": "You flood the school toilets washing it and become known as Splash.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
