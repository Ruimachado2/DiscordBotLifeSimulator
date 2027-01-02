# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_pet_genius_cat [pets_and_animals/after_pet_genius_cat.py]: eat_its_tuna_and_leave on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_pet_genius_cat, when "eat_its_tuna_and_leave" went well.

EVENT = {
    "id": "then_pet_genius_cat",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_pet_genius_cat",
        "option": "eat_its_tuna_and_leave",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Professor's Counter-Offer",
    "description": "You ate Professor Biscuits' tuna and walked out. A second letter on even thicker paper says there is a cat who **would like to work with someone as brave as you**.",
    "options": [
        {
            "label": "Go into business",
            "description": "Equal partners, allegedly",
            "critical_success": "Your business together is wonderful. The Professor does the sums, you answer the door and you make lots of money.",
            "success": "A profitable first week.",
            "mild_success": "You do well, though the cat takes the bigger half.",
            "mild_failure": "You mainly carry the cat.",
            "failure": "The cat fires you by lunchtime.",
            "critical_failure": "The cat spends your share on one enormous fish.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Invite it round to yours",
            "description": "Return the lunch",
            "critical_success": "You serve a feast, the cat purrs for the first time in years and you feel wonderfully honoured.",
            "success": "A civil lunch. Respect all round.",
            "mild_success": "It eats, then sniffs.",
            "mild_failure": "It brought its own.",
            "failure": "It moves all your things down to lower shelves.",
            "critical_failure": "It invites thirty colleagues, and your fridge never recovers.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Return the letter unopened",
            "description": "Keep your distance",
            "critical_success": "The cat is so impressed that you ignored it that it sends a tin of the very good tuna and asks for nothing.",
            "success": "Silence, and a good night's sleep.",
            "mild_success": "One more letter, then nothing.",
            "mild_failure": "It delivers the next one by hand.",
            "failure": "It sits on your step looking expensive.",
            "critical_failure": "You wake to find your shoes have been officially checked for tax.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
