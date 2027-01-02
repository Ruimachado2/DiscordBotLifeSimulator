# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_job_fortune_cookie_writer [weird_jobs/after_job_fortune_cookie_writer.py]: explain_it_s_just_biscuits on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_job_fortune_cookie_writer, when "explain_it_s_just_biscuits" went badly.

EVENT = {
    "id": "then_job_fortune_cookie_writer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_job_fortune_cookie_writer",
        "option": "explain_it_s_just_biscuits",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Followers of the Slip",
    "description": "**The woman in the large hat didn't believe it was just biscuits.** Now there's a small club of people in large hats meeting on your front path, listening to every word you say.",
    "options": [
        {
            "label": "Give them dull wisdom",
            "description": "'Wear a coat.' 'Floss.'",
            "critical_success": "Your sensible advice changes their lives so much that they leave a pile of money on the step and go home.",
            "success": "They note it down and drift off content.",
            "mild_success": "Half go. The rest want more.",
            "mild_failure": "They find deep meaning in 'bins on Monday'.",
            "failure": "One of them flosses at you.",
            "critical_failure": "Your advice about coats starts a heatwave fainting fit and they blame you.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Get a fact wrong on purpose",
            "description": "Ruin the mystery",
            "critical_success": "You're so hopelessly wrong that they apologise, take you for tea and become ordinary friends.",
            "success": "They lose faith and go home.",
            "mild_success": "They are not so sure now.",
            "mild_failure": "Your wrong answer turns out to be right.",
            "failure": "They call it a riddle and stay all night.",
            "critical_failure": "It comes true anyway, loudly, and twice as many hats arrive.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Turn the hose on them",
            "key": "put_the_hose_on",
            "description": "Gently",
            "critical_success": "It turns into a jolly water fight and they all go home glowing, having quite forgotten why they came.",
            "success": "They scatter. Peace.",
            "mild_success": "They scatter and regroup across the road.",
            "mild_failure": "They take it as a blessing.",
            "failure": "The hose kinks and only you get wet.",
            "critical_failure": "The hats are ruined, and you're handed the bill for seven.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
