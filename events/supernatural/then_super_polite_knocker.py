# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_polite_knocker [supernatural/after_super_polite_knocker.py]: say_it_s_not_a_good_time on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_polite_knocker, when "say_it_s_not_a_good_time" went well.

EVENT = {
    "id": "then_super_polite_knocker",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_polite_knocker",
        "option": "say_it_s_not_a_good_time",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "R.S.V.P.",
    "description": "**Your polite knocker took 'not now' very well.** A card has been slid under the door in neat, faint writing: 'Would another evening suit? Any one at all. Or none, which is also lovely.'",
    "options": [
        {
            "label": "Pick an evening",
            "description": "Put it in the diary",
            "critical_success": "They arrive on the dot with a gift of perfect quiet, and you sleep better than you have in years.",
            "success": "A charming, punctual, invisible visit.",
            "mild_success": "A nice visit, though they won't stop thanking you.",
            "mild_failure": "They come early and wait, audibly.",
            "failure": "You forget, and find a second card being very understanding.",
            "critical_failure": "They arrive with everyone they know, all asking if this is still all right.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Suggest the shed",
            "description": "A compromise",
            "critical_success": "They're thrilled to have a place of their own, and tidy it so well that you find money in an old jar.",
            "success": "They move in politely. The shed is spotless.",
            "mild_success": "They're content, though it's a bit draughty even for them.",
            "mild_failure": "They knock from inside the shed to ask if they may come out.",
            "failure": "They're too polite to say they hate it.",
            "critical_failure": "They apologise to every spider and you hear it all night.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Write 'none, thanks'",
            "description": "Honest and brief",
            "critical_success": "Back comes 'How refreshingly clear', with a pressed flower. You feel very light and happy.",
            "success": "'Of course.' And that's that.",
            "mild_success": "'Of course', written very small.",
            "mild_failure": "You feel very unkind for a day or two.",
            "failure": "A single damp teardrop mark appears on the mat.",
            "critical_failure": "They knock to apologise for asking, then to apologise for knocking.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
    ],
}
