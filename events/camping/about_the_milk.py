# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_about_those_teabags [camping/teabags.py]: leave_some_on_the_step on high failure (in 2 to 6 days)
# --- End of story links ---

# And the Milk?

EVENT = {
    "id": "camp_about_the_milk",
    "title": "And the Milk?",
    "description": "The teabags went, and then came the note about milk. There have now been four notes about milk. The latest one is stuck to your forehead.",
    "after": {
        "event": "camp_about_those_teabags",
        "option": "leave_some_on_the_step",
        "outcome": "failure",
        "in_days": [2, 6],
    },
    "once": True,
    "options": [
        {
            "label": "Put a jug on the step",
            "description": "Full fat, and a saucer for a lid.",
            "critical_success": "The jug comes back full of cream, with a note that just says 'PARTNERS'.",
            "success": "Milk taken, jug washed, notes over.",
            "mild_success": "It drinks half and leaves a polite line at the level.",
            "mild_failure": "Wrong sort of milk, it says.",
            "failure": "It asks, by note, about biscuits.",
            "critical_failure": "It takes the jug, and the next morning the fridge door is open.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Write back with terms",
            "description": "Milk on Mondays. That's it.",
            "critical_success": "It agrees, and pays a year ahead in old silver.",
            "success": "It signs with a damp thumbprint. Mondays it is.",
            "mild_success": "Mondays and alternate Fridays. You've been haggled.",
            "mild_failure": "It corrects your spelling and returns the draft.",
            "failure": "It sends counter-terms involving the sofa.",
            "critical_failure": "You sign the wrong side and now owe it a cow.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Say you're out of milk",
            "description": "Look it in the letterbox.",
            "critical_success": "It's so sorry for you that a fresh pint turns up on the step.",
            "success": "It accepts this with a sad little rustle.",
            "mild_success": "It leaves a shopping list, with 'milk' on it.",
            "mild_failure": "It has seen your fridge.",
            "failure": "It tells the next house you're hard up.",
            "critical_failure": "It goes to get some itself, on your account.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
