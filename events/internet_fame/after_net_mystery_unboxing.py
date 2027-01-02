# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_mystery_unboxing [internet_fame/mystery_unboxing.py]: post_it_back_unopened on a loss (in 2 to 8 days)
# May book:
#   then_net_mystery_unboxing [internet_fame/then_net_mystery_unboxing.py]: hum_back_at_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_mystery_unboxing, when "post_it_back_unopened" went badly.

EVENT = {
    "id": "after_net_mystery_unboxing",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_mystery_unboxing",
        "option": "post_it_back_unopened",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "A Word About Your Parcel",
    "description": "Trying to post the humming box back did not go well. Now the post office would like **a word about your parcel**, and has sent a form that is very faintly humming.",
    "options": [
        {
            "label": "Fill in the form",
            "description": "Every last box.",
            "critical_success": "It's so beautifully done that they close the matter and send you a book of stamps and a reward.",
            "success": "Accepted first time. The humming stops.",
            "mild_success": "Accepted, apart from one box marked 'describe the hum'.",
            "mild_failure": "They want it again in black ink.",
            "failure": "You tick 'yes' to 'Is it angry?'",
            "critical_failure": "Your form is returned with a fee for handling it and a new form about the old one.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Go and explain in person",
            "description": "Join the queue.",
            "critical_success": "The clerk has seen it all before, waves you through and shares her biscuits.",
            "success": "A short chat and it's sorted.",
            "mild_success": "Sorted, after most of an afternoon.",
            "mild_failure": "You reach the counter as the shutter comes down.",
            "failure": "They ask you to hum it for them, in front of the queue.",
            "critical_failure": "The whole queue blames you for the delay, and they are neighbours.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Hum back at it",
            "description": "Maybe it wants a duet.",
            "critical_success": "You strike a perfect harmony. The form signs itself and thanks you.",
            "success": "It stops humming. It seems happy.",
            "mild_success": "It joins in for a verse, then goes quiet.",
            "mild_failure": "It hums louder.",
            "failure": "It teaches you the tune and you can't stop.",
            "critical_failure": "Every envelope in the house takes it up, all night.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
