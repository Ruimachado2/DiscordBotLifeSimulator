# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_failing_mascot [weird_jobs/failing_team_mascot.py]: secretly_coach_the_team on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_failing_mascot, when "secretly_coach_the_team" went badly.

EVENT = {
    "id": "after_job_failing_mascot_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_failing_mascot",
        "option": "secretly_coach_the_team",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Supper With the Supporters",
    "description": "Your secret coaching did the Damp Turnips no favours, and it didn't stay secret. The Supporters' Club has invited you to **a fish supper 'to talk it all through'**.\n\nThere are six of them, and they've been loyal through everything.",
    "options": [
        {
            "label": "Say sorry properly",
            "description": "Over the mushy peas.",
            "critical_success": "They're so moved that they make you an honorary Turnip and hand you the whole raffle pot.",
            "success": "They forgive you. Someone gives you a scarf.",
            "mild_success": "You're forgiven, but you pay for the chips.",
            "mild_failure": "They sigh, one after another, for an hour.",
            "failure": "Your apology starts an argument about 1998.",
            "critical_failure": "The oldest fan cries into the vinegar and it's all your doing.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_success": "-S"},
        },
        {
            "label": "Defend your tactics",
            "description": "With salt pots on the tablecloth.",
            "critical_success": "Your salt pot diagram is brilliant. They beg you to show the manager, and pass the hat round for you.",
            "success": "A couple of them think you may have a point.",
            "mild_success": "They follow it up to the ketchup.",
            "mild_failure": "They point out which salt pot quit.",
            "failure": "You knock the vinegar over the club's historic scrapbook.",
            "critical_failure": "A full food fight breaks out and you pay for the breakages.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Lead a song",
            "description": "Loyalty is what they understand.",
            "critical_success": "Your turnip anthem has the whole chip shop on its feet, and they're still singing it at every match.",
            "success": "A rousing chorus. All is well.",
            "mild_success": "They join in from the second verse.",
            "mild_failure": "You sing the other team's song by mistake.",
            "failure": "Silence, broken by one man's fork.",
            "critical_failure": "You're escorted out by a very large, very gentle supporter.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
            "checks": {"social": 1},
        },
    ],
}
