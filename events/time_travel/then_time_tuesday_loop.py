# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_time_tuesday_loop [time_travel/after_time_tuesday_loop.py]: ask_him_what_he_remembers on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_time_tuesday_loop, when "ask_him_what_he_remembers" went badly.

EVENT = {
    "id": "then_time_tuesday_loop",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_time_tuesday_loop",
        "option": "ask_him_what_he_remembers",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Regarding Tuesdays",
    "description": "**Asking the pie man what he remembered was a mistake.** Now a letter has arrived, on greaseproof paper, inviting you to a meeting 'to clear up the matter of you'.",
    "options": [
        {
            "label": "Go to the meeting",
            "description": "At the pie shop",
            "critical_success": "You explain yourself so warmly that he shakes your hand, laughs and gives you a free pie every Friday.",
            "success": "You part on good terms, with gravy.",
            "mild_success": "He accepts half your story and all your apology.",
            "mild_failure": "He has a flip chart.",
            "failure": "He's invited the baker, who also has questions.",
            "critical_failure": "You reach for the salt and somehow the pie goes over again.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Reply by post",
            "description": "Keep it brief",
            "critical_success": "Your letter is so reasonable that he sends back an apology and a voucher for a family pie.",
            "success": "He accepts. Matter closed.",
            "mild_success": "He accepts, with amendments.",
            "mild_failure": "He replies within the hour, at length.",
            "failure": "Your envelope picks up gravy and he takes it as a threat.",
            "critical_failure": "You date it on a Tuesday, and he's beside himself.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Stay in on Tuesdays",
            "description": "Can't meet if you're not out",
            "critical_success": "You have the cosiest Tuesdays of your life, with books, blankets and not a crumb of bother.",
            "success": "Quiet Tuesdays. Lovely.",
            "mild_success": "Quiet, apart from the smell of pastry at the window.",
            "mild_failure": "You mistake Wednesday for safe.",
            "failure": "He delivers the meeting to your door.",
            "critical_failure": "He waits outside with a pie, and the neighbours start asking what you did to him.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
