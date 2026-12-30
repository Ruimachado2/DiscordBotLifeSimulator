# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   long_con_offer [long_con/offer.py]: say_no_thank_you on a win (in 2 to 8 days)
# --- End of story links ---

# Follows long_con_offer, when "say_no_thank_you" went well.

EVENT = {
    "id": "after_long_con_offer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "long_con_offer",
        "option": "say_no_thank_you",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "One Chair, No Charge",
    "description": "You said no thank you to Mr Sterling and stuck to it. Now a small chair has arrived on your step, **still warm**, with a label: 'For a person who knows their own mind.'",
    "options": [
        {
            "label": "Sit in it",
            "description": "It does look comfy",
            "critical_success": "It's the finest sit of your life. You find a coin down the side and wake up feeling ten years better.",
            "success": "Toasty and restful.",
            "mild_success": "Warm at first, then merely chair-like.",
            "mild_failure": "It cools the moment you sit.",
            "failure": "A leg is short and you go over sideways.",
            "critical_failure": "You doze off and miss the whole of the next morning, and an appointment with your own breakfast.",
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Send it back",
            "description": "You said no, and you meant it",
            "critical_success": "He sends a postcard of his hat, raised in salute. You feel enormously sensible.",
            "success": "Back it goes. That's that.",
            "mild_success": "Back it goes, though the carriage costs a little.",
            "mild_failure": "It comes back with a second label.",
            "failure": "You carry it all over town and can't find him.",
            "critical_failure": "You leave it at the café and they charge you for storing it.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_lost": {"mild_success": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Give it to someone cold",
            "description": "Someone at the bus stop could use it",
            "critical_success": "An old lady sits, sighs with joy and presses a toffee tin of savings on you as thanks. You keep one toffee and one coin.",
            "success": "A chilly stranger is made very happy.",
            "mild_success": "They like it, but say it's a bit small.",
            "mild_failure": "The bus company says you can't leave furniture.",
            "failure": "Nobody will take a free chair. They suspect a catch.",
            "critical_failure": "The chair ends up in the road and you're fined.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}
