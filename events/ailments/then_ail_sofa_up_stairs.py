# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_ail_sofa_up_stairs [ailments/after_ail_sofa_up_stairs.py]: direct_the_piano on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_ail_sofa_up_stairs, when "direct_the_piano" went badly.

EVENT = {
    "id": "then_ail_sofa_up_stairs",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_ail_sofa_up_stairs",
        "option": "direct_the_piano",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Sulking Piano",
    "description": "Your **directions for that piano** did not go well. It got in in the end, somehow, and now its owner is back to say it sounds like a cow in a drainpipe.",
    "options": [
        {
            "label": "Tune it yourself",
            "description": "How hard can a spanner be?",
            "critical_success": "Every note rings true. He cries, pays you and calls you a wizard.",
            "success": "It sounds like a piano again, and he's delighted.",
            "mild_success": "Most of it is in tune. He avoids the top end.",
            "mild_failure": "You tighten one string and lose your nerve.",
            "failure": "A string pings off and takes a china dog with it.",
            "critical_failure": "The whole lid drops on your fingers.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Play it something soothing",
            "description": "Perhaps it's only in shock.",
            "critical_success": "You coax out a tune so tender that the piano forgives everybody. The street stops to listen.",
            "success": "You play gently for half an hour and the honking sound goes away.",
            "mild_success": "It sounds better, or you're getting used to it.",
            "mild_failure": "The piano answers every chord with a groan.",
            "failure": "A pedal sticks and it drones all afternoon.",
            "critical_failure": "He thinks you're mocking it and shuts the lid on you.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Send for a real tuner",
            "description": "Know your limits, loudly.",
            "critical_success": "The tuner knows you from the stairs story and does it for free. All is forgiven.",
            "success": "A proper job, done in an hour. He's content.",
            "mild_success": "It's fixed, though the tuner tuts at you throughout.",
            "mild_failure": "The tuner is booked up for weeks.",
            "failure": "The tuner says it's been badly handled and looks at you.",
            "critical_failure": "You have to pay for the tuner's visit.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
