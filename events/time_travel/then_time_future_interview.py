# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_time_future_interview [time_travel/after_time_future_interview.py]: confess_it_was_all_made_up on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_time_future_interview, when "confess_it_was_all_made_up" went well.

EVENT = {
    "id": "then_time_future_interview",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_time_future_interview",
        "option": "confess_it_was_all_made_up",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Honest Ancestor",
    "description": "**You owned up to inventing quantum filing**, and the woman from the year 3000 accepted it. She has mentioned you to a museum, who'd like to display an Honest Person, live, for one afternoon.",
    "options": [
        {
            "label": "Stand on the plinth",
            "description": "Answer whatever they ask",
            "critical_success": "Visitors weep at your plain answers. The museum pays you in perfectly spendable present-day money.",
            "success": "You admit to not knowing things. People are amazed.",
            "mild_success": "You do well until someone asks if you're enjoying it.",
            "mild_failure": "A child asks what you look at online and you go quiet.",
            "failure": "You tell one tiny fib and the alarms go off.",
            "critical_failure": "You're relabelled 'Ordinary Liar' in front of everyone.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask for a tour instead",
            "description": "See the other exhibits",
            "critical_success": "You see wonders, understand several and come back noticeably cleverer.",
            "success": "A fine tour. They've still got teapots.",
            "mild_success": "Mostly a tour of the cloud's car park.",
            "mild_failure": "The exhibit on your century is just a traffic cone.",
            "failure": "You touch something.",
            "critical_failure": "You're locked in the Hall of Bins till closing, which is in 3001.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Send your shoe",
            "description": "They can display that",
            "critical_success": "The shoe is such a hit that they send back a pair from the future that never rubs.",
            "success": "Your shoe gets a little plaque.",
            "mild_success": "They say it's an honest shoe, mostly.",
            "mild_failure": "They wanted the other one.",
            "failure": "You're now one shoe short.",
            "critical_failure": "The shoe is tested for its age and found to be lying about its size, and you're fined for it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
