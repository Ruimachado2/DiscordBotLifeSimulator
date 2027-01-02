# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_self_assessment_form [work/self_assessment_form.py]: give_yourself_all_fives on a win (in 2 to 8 days)
# --- End of story links ---

# Follows work_self_assessment_form, when "give_yourself_all_fives" went well.

EVENT = {
    "id": "after_work_self_assessment_form",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_self_assessment_form",
        "option": "give_yourself_all_fives",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "Ask the Five",
    "description": "News of **your straight fives** has got out. A nervous stranger stops you at the bus stop with a blank review form: 'They say you just put five. How do you live with yourself?'",
    "options": [
        {
            "label": "Teach them your ways",
            "description": "Be brave, pen out.",
            "critical_success": "They get fives, a raise and send you a very generous thank-you.",
            "success": "They leave feeling very proud.",
            "mild_success": "They write four, and apologise for it.",
            "mild_failure": "They put five in the date box.",
            "failure": "They write five on their actual hand.",
            "critical_failure": "They hand in your name as their referee, and you're asked to prove every five.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Charge for a class",
            "key": "charge_for_a_seminar",
            "description": "Confidence costs.",
            "critical_success": "You fill a church hall and go home with a very heavy envelope.",
            "success": "A dozen people pay to say 'five' in unison.",
            "mild_success": "Two come, and one is lost.",
            "mild_failure": "They want refunds if they only get a three.",
            "failure": "The hall costs more than the takings.",
            "critical_failure": "A pupil gets the lowest score, a one, and takes you to court.",
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_lost": {"failure": "-S", "critical_failure": "-L"},
        },
        {
            "label": "Admit it was mostly crisps",
            "description": "The truth, for once.",
            "critical_success": "Your honesty moves them so much they buy you a big bag of crisps and a fresh start.",
            "success": "You both laugh and fill in an honest one.",
            "mild_success": "They look deeply let down.",
            "mild_failure": "They write 'crisps' on their own form.",
            "failure": "They record it on their phone.",
            "critical_failure": "The recording gets passed round, and there's a bill for crisps you claimed were 'research'.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
