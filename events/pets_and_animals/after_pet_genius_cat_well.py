# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_genius_cat [pets_and_animals/genius_cat.py]: put_it_to_work on a win (in 2 to 8 days)
# --- End of story links ---

# Follows pet_genius_cat, when "put_it_to_work" went well.

EVENT = {
    "id": "after_pet_genius_cat_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "pet_genius_cat",
        "option": "put_it_to_work",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Professor Takes a Holiday",
    "description": "You **put Professor Biscuits to work**, and the cat's accounting business has done very well. This morning there's a note on the laptop: the Professor is taking a holiday, and you have been chosen to fill in.",
    "options": [
        {
            "label": "Cover the clients",
            "description": "How hard can it be",
            "critical_success": "You muddle through so well that a client sends a bonus and the Professor, on return, gives you one slow blink.",
            "success": "You keep things ticking over and pocket a fair share.",
            "mild_success": "You manage, though one tax form is mostly doodles.",
            "mild_failure": "A client asks why you don't purr like the other one.",
            "failure": "You send off a tax form for the wrong year.",
            "critical_failure": "You send the Professor's private opinions to the whole client list.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Impersonate the cat",
            "description": "Emails only, paw style",
            "critical_success": "Your 'Do better' is so convincing that clients double their fees out of respect.",
            "success": "Nobody suspects a thing, and the money comes in.",
            "mild_success": "One client asks for a video call. Your connection 'fails'.",
            "mild_failure": "You use an exclamation mark. Suspicion grows.",
            "failure": "You're caught on camera in cat ears.",
            "critical_failure": "The Professor finds out, and invoices you for use of name.",
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take a holiday too",
            "key": "take_leave_too",
            "description": "Out of office, both of us",
            "critical_success": "You and the Professor's clients all get a proper rest, and they reward you for the example.",
            "success": "A sunny, lazy time with the laptop firmly shut.",
            "mild_success": "You rest, checking emails only every hour.",
            "mild_failure": "Clients queue at your door with shoeboxes of receipts.",
            "failure": "A deadline passes while you doze.",
            "critical_failure": "The Professor returns early, sees the backlog and stares at you all night.",
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
