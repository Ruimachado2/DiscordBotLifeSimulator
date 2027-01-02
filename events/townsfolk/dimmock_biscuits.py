# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_town_dimmock_biscuits [townsfolk/after_town_dimmock_biscuits.py]: put_the_kettle_on on a win (in 2 to 8 days)
#   after_town_dimmock_biscuits_badly [townsfolk/after_town_dimmock_biscuits_badly.py]: put_the_kettle_on on a loss (in 2 to 8 days)
# --- End of story links ---

# The friendly cop.

EVENT = {
    "id": "town_dimmock_biscuits",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "weight": 12,
    "title": "A Friendly Visit",
    "description": "**Inspector Dimmock** is on your step with a tin of biscuits and no case at all. 'I just like to stay in touch,' says Dimmock, and looks past you at the kettle.",
    "options": [
        {
            "label": "Put the kettle on",
            "description": "Come in.",
            "critical_success": "Dimmock is so happy that the tin stays, and so does a reward poster for something you then find in your own shed.",
            "success": "A pleasant hour, and you learn where not to park.",
            "mild_success": "Dimmock eats your biscuits instead of theirs.",
            "mild_failure": "Dimmock stays until the ten o'clock news.",
            "failure": "Dimmock finds something on your shelf that was reported missing.",
            "critical_failure": "You're taken in for questioning about the biscuits.",
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Report a suspicious gnome",
            "description": "Give him something.",
            "critical_success": "It was wanted in three counties. There's a reward.",
            "success": "Dimmock takes notes all over the back of a hand, and is thrilled.",
            "mild_success": "Dimmock says they'll keep an eye on it.",
            "mild_failure": "Dimmock arrests the wrong gnome.",
            "failure": "It was a small man called Kevin. Apologies are due.",
            "critical_failure": "The gnome presses charges.",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L", "success": "+XS"},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you're in the bath",
            "description": "Through the letterbox.",
            "critical_success": "Dimmock leaves the whole tin on the step, with a note.",
            "success": "Dimmock leaves.",
            "mild_success": "Dimmock leaves, slowly.",
            "mild_failure": "Dimmock offers to wait.",
            "failure": "Dimmock breaks in to save you from drowning.",
            "critical_failure": "Dimmock calls for backup. Backup is the fire brigade.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
