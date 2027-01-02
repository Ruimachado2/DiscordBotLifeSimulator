# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_donate_junk [museum/donate_junk.py]: donate_the_brown_thing on mild failure (in 2 to 6 days)
# --- End of story links ---

# The Toffee in the Bag

EVENT = {
    "id": "mus_toffee_bag",
    "title": "The Toffee in the Bag",
    "description": "The very old toffee the museum handed back is still in its bag on your kitchen table. It has not gone soft. It may, if anything, have gone harder.",
    "after": {
        "event": "mus_donate_junk",
        "option": "donate_the_brown_thing",
        "outcome": "mild_failure",
        "in_days": [2, 6],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Eat it",
            "description": "It was food once.",
            "critical_success": "It's the finest toffee ever made. You taste a summer you weren't alive for.",
            "success": "After an hour of sucking it turns out to be rather good.",
            "mild_success": "It tastes of drawer, mostly.",
            "mild_failure": "Your jaws are stuck together for the afternoon.",
            "failure": "It takes a filling with it.",
            "critical_failure": "It takes two fillings and your good opinion of the past.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Sell it as an antique",
            "description": "It has had only one careful owner.",
            "critical_success": "A collector of old sweets pays a remarkably large sum and asks if the drawer has any more.",
            "success": "Someone buys it, sight unseen, and seems delighted.",
            "mild_success": "It sells for about the price of the postage.",
            "mild_failure": "The only offer is from the museum, who want it as a doorstop, for free.",
            "failure": "The buyer sends it back and wants their postage.",
            "critical_failure": "It breaks the buyer's letterbox on the way in, and you pay for it.",
            "checks": {"social": 1},
            "critical_success_effects": {"money": 200},
            "effects": {"social": "+XS"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Put it back in the drawer",
            "description": "Let the future decide.",
            "critical_success": "While you're in there you find an envelope of money you'd clean forgotten.",
            "success": "Back with the bent things, where it belongs.",
            "mild_success": "The drawer closes, with effort.",
            "mild_failure": "The drawer now won't shut at all.",
            "failure": "The toffee has stuck to the bus ticket. A great loss.",
            "critical_failure": "The drawer is now one solid toffee-coloured object. You've lost the lot.",
            "effects": {"stress": "-XS"},
            "difficulty": "easy",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
