# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_parrot_interview [weird_jobs/parrot_interview.py]: squawk_back_at_him on a win (in 2 to 8 days)
# --- End of story links ---

# Follows job_parrot_interview, when "squawk_back_at_him" went well.

EVENT = {
    "id": "after_job_parrot_interview",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_parrot_interview",
        "option": "squawk_back_at_him",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Reference from Mr Pickles",
    "description": "**Your squawk in the boardroom** made an impression. A crate arrives from Featherstone & Partners, containing a reference in claw writing and an invitation to translate at a very important pet shop dispute.",
    "options": [
        {
            "label": "Translate faithfully",
            "description": "Every squawk, word for word.",
            "critical_success": "You end a nine-year feud and both sides pay you handsomely.",
            "success": "The budgies and the owner shake on it. You're paid.",
            "mild_success": "You understand most of it and get most of the money.",
            "mild_failure": "You translate a compliment as a complaint.",
            "failure": "You lose your voice in the second hour.",
            "critical_failure": "You faithfully pass on a word no shop owner should hear, and are chased out with a broom.",
            "effects": {"intelligence": "+M", "money": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Improve on what they say",
            "description": "Make peace with small lies.",
            "critical_success": "Your inventions are so lovely that everyone cries and throws money at you.",
            "success": "Peace breaks out, built entirely on small lies.",
            "mild_success": "It works until somebody asks for it in writing.",
            "mild_failure": "A minah bird speaks English and tells on you.",
            "failure": "You promise bird seed that you can't get.",
            "critical_failure": "You accidentally announce a wedding between the owner and a cockatoo, and pay for the hat.",
            "effects": {"money": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Frame the reference",
            "description": "Stop while you're winning.",
            "critical_success": "An employer sees it on your wall and is so impressed that a cash bonus follows.",
            "success": "It looks wonderful. You feel like someone people would want to hire.",
            "mild_success": "The claw marks are hard to read.",
            "mild_failure": "It smells strongly of seed.",
            "failure": "A visitor asks questions you can't answer without looking silly.",
            "critical_failure": "It contains, on closer reading, several opinions about your handshake, and everyone reads it.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
