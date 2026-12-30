# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_fortune_cookie_writer [weird_jobs/fortune_cookie_writer.py]: make_the_fortunes_oddly_specific on a win (in 2 to 8 days)
# May book:
#   then_job_fortune_cookie_writer [weird_jobs/then_job_fortune_cookie_writer.py]: explain_it_s_just_biscuits on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_fortune_cookie_writer, when "make_the_fortunes_oddly_specific" went well.

EVENT = {
    "id": "after_job_fortune_cookie_writer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_fortune_cookie_writer",
        "option": "make_the_fortunes_oddly_specific",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Private Commission",
    "description": "**Your oddly specific fortune cookies started coming true**, and people have noticed who wrote them. A woman in a large hat is waiting at your door with a blank slip of paper.",
    "options": [
        {
            "label": "Write her a fortune",
            "description": "Choose carefully.",
            "critical_success": "It comes true by teatime, to her great joy, and she pays you more than she should.",
            "success": "She reads it, gasps and pays up.",
            "mild_success": "Half of it comes true. She pays half.",
            "mild_failure": "You write about geese. She asked about love.",
            "failure": "It comes true for you instead, and it was about a puddle.",
            "critical_failure": "It says 'You will lose your hat', and she holds you responsible for the gale.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
        },
        {
            "label": "Write one for yourself",
            "description": "About time.",
            "critical_success": "'A very good week.' It is, from start to finish.",
            "success": "'You will find your other sock.' You do, and it feels huge.",
            "mild_success": "'Lunch will be nice-ish.' Accurate.",
            "mild_failure": "You spend all day waiting for it to happen.",
            "failure": "You've written 'trip' when you meant 'journey'.",
            "critical_failure": "'Hello.' It has been following you about saying it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Explain it's just biscuits",
            "description": "You don't have powers.",
            "critical_success": "She's so relieved that she takes you to lunch and you talk for hours.",
            "success": "She accepts it with good grace.",
            "mild_success": "She half believes you and leaves the slip, in case.",
            "mild_failure": "She says that's exactly what a prophet would say.",
            "failure": "She tells the whole bus queue you're hiding your gift.",
            "critical_failure": "She sits on your step until something comes true.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
    ],
}
