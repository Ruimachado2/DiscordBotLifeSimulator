# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_school_pencil_case_inspection [school/after_school_pencil_case_inspection.py]: admit_it_was_just_a_mess on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_school_pencil_case_inspection, when "admit_it_was_just_a_mess" went well.

EVENT = {
    "id": "then_school_pencil_case_inspection",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_school_pencil_case_inspection",
        "option": "admit_it_was_just_a_mess",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "The Honest Opinion",
    "description": "**Owning up to the mess** went down well with Mrs Pettigrew. So well that she has called you into the empty art room, pulled a cloth off her own painting and asked what you really think.",
    "options": [
        {
            "label": "Tell her the truth",
            "description": "It's a brown horse. Or a sofa",
            "critical_success": "You say the sky is lovely and the horse is a sofa. She agrees, fixes it and glows for a week.",
            "success": "She thanks you. Nobody has been straight with her in years.",
            "mild_success": "She takes it on the chin, though the chin wobbles.",
            "mild_failure": "She explains for twenty minutes why it has to be brown.",
            "failure": "She puts the cloth back on very slowly.",
            "critical_failure": "It's not a horse or a sofa. It's her mother.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Say it's wonderful",
            "description": "Kindness has its uses",
            "critical_success": "She is so cheered that she enters it for the county show and gives you her good pencils.",
            "success": "She beams and puts the kettle on.",
            "mild_success": "She beams, then asks which bit you like best. You pick a bit.",
            "mild_failure": "She asks why, and you say 'the colours'. There is one.",
            "failure": "She can tell. She looks at your pencil case.",
            "critical_failure": "She gives you the painting, to keep, and asks to see it hung.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Suggest one small change",
            "description": "A helpful friend of art",
            "critical_success": "Your idea is brilliant. The painting wins a rosette and she tells everyone it was you.",
            "success": "She adds a gate and it all makes sense.",
            "mild_success": "She tries it, then paints it out again.",
            "mild_failure": "Your small change turns out to be a very large one.",
            "failure": "She hands you the brush and you drip on the good bit.",
            "critical_failure": "The painting falls face down on the palette, and you both stare at it.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
