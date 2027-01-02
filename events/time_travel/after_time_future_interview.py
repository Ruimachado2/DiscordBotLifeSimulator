# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_future_interview [time_travel/future_interview.py]: bluff_confidently on a win (in 2 to 8 days)
# May book:
#   then_time_future_interview [time_travel/then_time_future_interview.py]: confess_it_was_all_made_up on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_future_interview, when "bluff_confidently" went well.

EVENT = {
    "id": "after_time_future_interview",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_future_interview",
        "option": "bluff_confidently",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "A Call From the Cloud",
    "description": "**Your bluff about quantum filing convinced the interviewer from the year 3000 more than it should have.** Her cloud is back outside, and she'd like you to give a short talk to her class.",
    "options": [
        {
            "label": "Bluff the whole class",
            "description": "It worked once.",
            "critical_success": "The class takes notes in awe, and you're paid a speaker's fee in perfectly good present-day money.",
            "success": "They applaud. One says it changed her view of lawnmowers.",
            "mild_success": "It goes well until a child asks what a filing is.",
            "mild_failure": "You forget what you were saying and talk about your lunch.",
            "failure": "A student has actually read about you, and disagrees.",
            "critical_failure": "Your talk becomes the standard textbook, and the future is filed wrongly for ever.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Confess it was all made up",
            "description": "Before it goes further.",
            "critical_success": "They're thrilled: honesty is extinct in 3000. You're given a medal that hums.",
            "success": "She laughs, thanks you and gives you a proper lesson in return.",
            "mild_success": "She forgives you, but takes back some of her respect.",
            "mild_failure": "The class looks confused and asks if this is part of the act.",
            "failure": "She marks you down in something very permanent.",
            "critical_failure": "The confession causes a small paradox and you live through lunch twice.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "honest",
        },
        {
            "label": "Send your apologies",
            "description": "Say you're busy washing your hair.",
            "critical_success": "She leaves a thank-you anyway, a seed from the future that grows into an excellent tomato.",
            "success": "The cloud drifts off with no hard feelings.",
            "mild_success": "She waits an hour before giving up.",
            "mild_failure": "The cloud rains on your step to make a point.",
            "failure": "She sends a recording of her disappointed class.",
            "critical_failure": "The cloud won't leave, and your washing never dries.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
