# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_bagging_area [gadgets/bagging_area.py]: confess_to_everything on a win (in 2 to 8 days)
# May book:
#   then_tech_bagging_area [gadgets/then_tech_bagging_area.py]: hear_it_out on a win (in 2 to 8 days)
# --- End of story links ---

# Follows tech_bagging_area, when "confess_to_everything" went well.

EVENT = {
    "id": "after_tech_bagging_area",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_bagging_area",
        "option": "confess_to_everything",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Checkout Has Something to Say",
    "description": "You confessed to the self-checkout and it heard you out. Today it sees you coming, dims its screen and asks, very quietly, whether **it can tell you something**.",
    "options": [
        {
            "label": "Hear it out",
            "description": "It listened to you, after all.",
            "critical_success": "It has never had a day off. You listen, and it prints you a voucher from the heart.",
            "success": "It feels much better. You walk out glowing with usefulness.",
            "mild_success": "It gets through most of it before a queue forms.",
            "mild_failure": "Its secret is long and mainly about barcodes.",
            "failure": "Halfway through, it remembers itself and accuses you of an unexpected item.",
            "critical_failure": "It cries receipt paper over the whole shop and you are asked to help roll it up.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Advise it to speak to a manager",
            "description": "Proper channels.",
            "critical_success": "It does, gets a rest every afternoon and is your friend for life.",
            "success": "It thinks this is very sensible and thanks you.",
            "mild_success": "It says it will think about it, and beeps thoughtfully.",
            "mild_failure": "The manager arrives and you end up explaining the whole thing yourself.",
            "failure": "It takes this as rejection and weighs your bananas very slowly.",
            "critical_failure": "It announces to the whole shop that you don't care.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Use the till with a person",
            "description": "You're not ready for this.",
            "critical_success": "The person on the till is delightful and you have the best chat of the week.",
            "success": "A calm, ordinary purchase. Lovely.",
            "mild_success": "You get served, though the checkout watches you the whole time.",
            "mild_failure": "The queue is very long and the checkout keeps sighing your name.",
            "failure": "The person on the till asks what you've done to their machine.",
            "critical_failure": "The checkout calls after you, at full volume, with everything you told it.",
            "effects": {"social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
