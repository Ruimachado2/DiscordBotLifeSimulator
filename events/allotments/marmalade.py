# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_shed_orangery [allotments/shed_orangery.py]: water_every_tree on a win (in 3 to 9 days)
# --- End of story links ---

# Follows watering the orange trees down the shed corridor.

EVENT = {
    "id": "allot_marmalade",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Box From the Orange Trees",
    "description": "A box of oranges is on your step. 'Back now,' says the note from the allotment holder with the very big shed. 'The trees asked after you.' The box is bigger on the inside.",
    "after": {
        "event": "allot_shed_orangery",
        "option": "water_every_tree",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Make marmalade",
            "description": "All of it.",
            "critical_success": "It sets perfectly, golden and clear, and tastes of summer. The village shop buys every jar.",
            "success": "Twenty jars of very good marmalade.",
            "mild_success": "Six jars and a sticky floor.",
            "mild_failure": "It will not set. You have orange soup.",
            "failure": "The pan boils over and sticks itself to the cooker for ever.",
            "critical_failure": "The crate keeps refilling until there's nowhere left to stand.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Share them round the street",
            "conduct": "kind",
            "description": "Door to door.",
            "critical_success": "The whole street has a sunny week and votes you their favourite person in it.",
            "success": "Everyone gets a bag. Everyone smiles.",
            "mild_success": "Most people take one, warily.",
            "mild_failure": "Number eight thinks you're selling something.",
            "failure": "You knock on the same door three times.",
            "critical_failure": "Somebody finds a very small gardener in theirs, and he is furious.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Climb into the crate for the last one",
            "description": "It is right at the bottom.",
            "critical_success": "At the bottom is a deckchair in the sun. You come back an hour later, years lighter.",
            "success": "You get the last orange, and it's the best.",
            "mild_success": "You get it, and a mild sunburn.",
            "mild_failure": "The bottom is further than you thought.",
            "failure": "You fall in headfirst.",
            "critical_failure": "You're in there till somebody hears you shouting.",
            "checks": {"fitness": 1},
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
        },
    ],
}
