# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_forgotten_mug [home_life/forgotten_mug.py]: pretend_you_never_saw_it on a loss (in 5 to 12 days)
# May book:
#   home_mug_embassy [home_life/mug_embassy.py]: give_them_independence_and_a_windowsill on a win (in 6 to 15 days)
# --- End of story links ---

# The forgotten mug that was ignored has been getting on with things.

EVENT = {
    "id": "home_mug_civilisation",
    "title": "The Mug Has Developed",
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "after": {
        "event": "home_forgotten_mug",
        "option": "pretend_you_never_saw_it",
        "outcome": "loss",
        "in_days": [
            5,
            12,
        ],
    },
    "description": "The mug you pretended not to see has noticed. A tiny bridge now runs from the rim to the bedside table. There are lights. Something very small has planted a flag on your phone charger.",
    "options": [
        {
            "label": "Declare yourself their god",
            "description": "Somebody has to.",
            "critical_failure": "They're atheists. They're also armed with tiny pins, there are nine million of them, and by morning there is a very small statue where you used to be.",
            "deadly": "Overthrown by the civilisation in their own mug",
            "failure": "They pray for a new charger, loudly, until four in the morning.",
            "mild_failure": "They accept you, but only as a minor god, for weekends.",
            "mild_success": "A small offering of one crumb appears daily. It's something.",
            "success": "You are worshipped modestly and tastefully. It does wonders for your mood.",
            "critical_success": "They build a statue of you out of sugar. It's the most flattering likeness you've ever had.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Wash the whole civilisation away",
            "description": "Hot water. No witnesses.",
            "critical_failure": "They flee up your sleeve. You find settlements for weeks.",
            "failure": "They've built flood defences. The sink hasn't.",
            "mild_failure": "It takes three washes and you feel quite bad about it.",
            "mild_success": "The mug is clean. You observe a short silence.",
            "success": "Gleaming. The room smells better than it has in a month.",
            "critical_success": "Under the last scrap of fur is a tiny chest of tiny gold that turns out to be real gold.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "stress": "-M",
                "health": "+S",
            },
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Give them independence and a windowsill",
            "conduct": "kind",
            "description": "The grown-up answer.",
            "critical_failure": "They take over the whole windowsill, then the curtain, then your best jumper.",
            "failure": "They reject the windowsill as too draughty and stay where they are.",
            "mild_failure": "They move, slowly, over several days. You can't open the window now.",
            "mild_success": "They take the windowsill. You are polite to each other, but not friendly.",
            "success": "A peaceful handover. They send you a thank-you note you need a lens to read.",
            "critical_success": "The new nation thrives and names a street, a bank holiday and a small cheese after you.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
    "once": True,
}
