# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_incoming_bouquet [weddings/incoming_bouquet.py]: stand_very_still on a loss (in 2 to 8 days)
# May book:
#   then_wed_incoming_bouquet [weddings/then_wed_incoming_bouquet.py]: ask_them_to_cut_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows wed_incoming_bouquet, when "stand_very_still" went badly.

EVENT = {
    "id": "after_wed_incoming_bouquet",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "wed_incoming_bouquet",
        "option": "stand_very_still",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Bouquet Film",
    "description": "**You stood very still for that bouquet, and it got the better of you.** The wedding video has arrived, and the happy couple want to know if they can enter your moment into a clip competition.",
    "options": [
        {
            "label": "Give your blessing",
            "description": "Fame at last.",
            "critical_success": "The clip wins, the couple split the prize with you and strangers call you a good sport.",
            "success": "It's runner-up, and you get a small slice of the prize.",
            "mild_success": "It gets a few laughs and no prize.",
            "mild_failure": "It's played in slow motion at every family do they have.",
            "failure": "It goes round the whole town with a jaunty tune.",
            "critical_failure": "It becomes the advert for a hay fever remedy, unpaid.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Ask them to cut it",
            "description": "Some moments are private.",
            "critical_success": "They cut it, apologise and send you a fresh bouquet all of your own.",
            "success": "It's snipped out cleanly.",
            "mild_success": "They cut it but keep a still.",
            "mild_failure": "They say it's the best part of the day.",
            "failure": "They enter it anyway, under your full name.",
            "critical_failure": "They make a director's cut with your face on a loop.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Practise catching",
            "description": "There'll be other weddings.",
            "critical_success": "You develop reflexes so fine that you catch a falling vase on the way home.",
            "success": "You're soon plucking tea towels out of the air.",
            "mild_success": "You catch one in three.",
            "mild_failure": "You catch a cold.",
            "failure": "You take a cabbage to the nose.",
            "critical_failure": "A practice bouquet goes through the window.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
    ],
}
