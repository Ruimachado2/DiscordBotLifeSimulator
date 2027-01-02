# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_fortune_cookie_writer [weird_jobs/fortune_cookie_writer.py]: make_the_fortunes_oddly_specific on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_fortune_cookie_writer, when "make_the_fortunes_oddly_specific" went badly.

EVENT = {
    "id": "after_job_fortune_cookie_writer_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_fortune_cookie_writer",
        "option": "make_the_fortunes_oddly_specific",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "An Apology in Cookie Form",
    "description": "Those oddly specific fortunes of yours caused trouble and complaints. Lucky Crunch Cookie Co. wants **a public apology**, and they want it to fit inside a biscuit.\n\nYou have twelve words.",
    "options": [
        {
            "label": "Write a sincere one",
            "description": "Short, humble, heartfelt.",
            "critical_success": "'Sorry. Truly. Have a lovely day.' It charms the nation, and the company pays you a bonus for saving them.",
            "success": "It's accepted. The complaints stop.",
            "mild_success": "Mostly accepted, though one person is still angry.",
            "mild_failure": "Some people say you don't really mean it.",
            "failure": "A misprint reads 'Sorry you're truly lovely'. People are confused and cross.",
            "critical_failure": "It arrives in the same cookie as an oddly specific fortune, and it all starts again.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Blame the cookie",
            "description": "'The biscuit did it.'",
            "critical_success": "The public agrees that cookies are tricky things, and you're paid for a second one.",
            "success": "It gets a laugh, and that's enough.",
            "mild_success": "Some believe it. The cookie industry doesn't.",
            "mild_failure": "Nobody is fooled.",
            "failure": "The bakers walk out in protest.",
            "critical_failure": "The company sends you a bill for saying bad things about its biscuits.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Apologise very specifically",
            "description": "Name names and times.",
            "critical_success": "'Dear Nigel, 4:10, sorry about the bother.' Every single one comes true in the nicest way, and there's a book deal.",
            "success": "People find it strangely calming.",
            "mild_success": "Only the Nigels are satisfied.",
            "mild_failure": "A different Nigel wants to know what you know.",
            "failure": "Every Derek in the land feels left out.",
            "critical_failure": "Everyone stays indoors at 4:10, and the letters arrive by the sack.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L"},
        },
    ],
}
