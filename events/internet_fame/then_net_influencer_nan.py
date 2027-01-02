# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_influencer_nan [internet_fame/after_net_influencer_nan.py]: take_the_lesson on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_influencer_nan, when "take_the_lesson" went badly.

EVENT = {
    "id": "then_net_influencer_nan",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_influencer_nan",
        "option": "take_the_lesson",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Nan's Second Lesson",
    "description": "Nan's video lesson did not go your way. She blames her own teaching, and has turned up with **a whiteboard and a flask** for another go.",
    "options": [
        {
            "label": "Try again properly",
            "description": "Listen this time",
            "critical_success": "You get it right first time. Nan cries into the flask and her followers adore you.",
            "success": "A good clean video, and she's proud.",
            "mild_success": "You improve, a bit, around the middle.",
            "mild_failure": "You talk to the wrong end of the camera.",
            "failure": "The whiteboard falls on the cat next door.",
            "critical_failure": "The ring light goes over, breaks and takes the lesson with it.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Teach Nan something",
            "description": "Swap places",
            "critical_success": "She loves it so much that she slips you some pocket money for your trouble and tells everyone you're a genius.",
            "success": "She picks it up and is thrilled.",
            "mild_success": "She gets it, after the ninth try.",
            "mild_failure": "She says she knew that already, and then doesn't.",
            "failure": "She presses something and deletes a year of videos.",
            "critical_failure": "She goes live by accident while you're in your pyjamas.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-XS"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Say you're better in person",
            "description": "Make tea, not videos",
            "critical_success": "You have the best afternoon together in ages, with no cameras and far too much cake.",
            "success": "A lovely chat. The flask is excellent.",
            "mild_success": "A nice visit, partly filmed.",
            "mild_failure": "She looks a little hurt, then carries on about lighting.",
            "failure": "She films you saying it.",
            "critical_failure": "The video is titled 'My Grandchild Gave Up', and it does very well.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
