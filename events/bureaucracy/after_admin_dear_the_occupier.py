# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_dear_the_occupier [bureaucracy/dear_the_occupier.py]: write_back_sarcastically on a loss (in 2 to 8 days)
# May book:
#   then_admin_dear_the_occupier [bureaucracy/then_admin_dear_the_occupier.py]: explain_that_was_irony on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_dear_the_occupier, when "write_back_sarcastically" went badly.

EVENT = {
    "id": "after_admin_dear_the_occupier",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_dear_the_occupier",
        "option": "write_back_sarcastically",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Officer About Your Letter",
    "description": "Your **sarcastic reply to the Occupier letter** did not end the matter. An officer from the Department of Tone is now on the step, holding your letter between finger and thumb.",
    "options": [
        {
            "label": "Apologise handsomely",
            "description": "Be as sincere as you possibly can",
            "critical_success": "He is so moved that he stamps you the Occupier for life and gives you the little stamp to keep.",
            "success": "He accepts it and crosses something out with satisfaction.",
            "mild_success": "He accepts it, but asks you to repeat one bit with more feeling.",
            "mild_failure": "He says the apology sounds a bit sarcastic too.",
            "failure": "You giggle halfway through and he writes that down.",
            "critical_failure": "Your apology is filed as a second offence, with a small penalty.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"council": "+1"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Explain that was irony",
            "description": "With examples",
            "critical_success": "He has never understood irony until now. He weeps, thanks you and shuts the case.",
            "success": "He follows the argument and reluctantly closes the file.",
            "mild_success": "He half gets it and half closes the file.",
            "mild_failure": "He asks you to draw a diagram.",
            "failure": "You explain so long that he takes off his shoes and stays for supper.",
            "critical_failure": "He enrols you on a compulsory course called Saying What You Mean.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Ask him to prove he's an officer",
            "description": "Within seven days",
            "critical_success": "He can't. Ashamed, he hands you his badge and a voucher and runs away.",
            "success": "He goes back for his paperwork and is never seen again.",
            "mild_success": "He finds a bus pass, which he says will do, and you agree that nobody wins.",
            "mild_failure": "He has three proofs ready and is delighted to show them slowly.",
            "failure": "He has you sign for having seen each one.",
            "critical_failure": "He makes you wait on the doorstep while he looks for his card.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
        },
    ],
}
