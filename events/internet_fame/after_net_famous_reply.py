# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_famous_reply [internet_fame/famous_reply.py]: delete_the_app_for_a_week on a loss (in 2 to 8 days)
# May book:
#   then_net_famous_reply [internet_fame/then_net_famous_reply.py]: explain_it_properly on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_famous_reply, when "delete_the_app_for_a_week" went badly.

EVENT = {
    "id": "after_net_famous_reply",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_famous_reply",
        "option": "delete_the_app_for_a_week",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "There's No Hiding",
    "description": "Deleting the app didn't keep the Dazzle Moonbeam fuss away from you. Now a radio show wants you on air to **explain the kettle remark** at last.",
    "options": [
        {
            "label": "Explain it properly",
            "description": "With an actual kettle.",
            "critical_success": "Your demonstration is so fair and funny that Dazzle herself rings in to agree.",
            "success": "You make your case well, and people respect it.",
            "mild_success": "You explain it reasonably, though the kettle boils too soon.",
            "mild_failure": "The kettle is too quiet and your point is lost.",
            "failure": "You say something ruder about the second verse by accident.",
            "critical_failure": "You scald your thumb and yelp the chorus, live, in perfect imitation.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Praise the song",
            "description": "A full change of heart.",
            "critical_success": "You're so gushing that Dazzle sends you a signed kettle and all is well.",
            "success": "Her fans forgive you on the spot.",
            "mild_success": "Most of them forgive you.",
            "mild_failure": "Nobody believes a word of it.",
            "failure": "You can't remember the title.",
            "critical_failure": "You praise another singer's song, and now two fan clubs want you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
        },
        {
            "label": "Don't turn up",
            "description": "Radio can't see you hide.",
            "critical_success": "They play an hour of kettles in your honour and the joke ends there, happily.",
            "success": "They move on to a story about a marrow.",
            "mild_success": "They mention you once and move on.",
            "mild_failure": "They read your old comment out in a silly voice.",
            "failure": "They ring you live while you're still in bed.",
            "critical_failure": "They send a van with a speaker on top to find you.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
