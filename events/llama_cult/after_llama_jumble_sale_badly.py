# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_jumble_sale [llama_cult/jumble_sale.py]: donate_something_humble on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_jumble_sale, when "donate_something_humble" went badly.

EVENT = {
    "id": "after_llama_jumble_sale_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_jumble_sale",
        "option": "donate_something_humble",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Too Grand by Half",
    "description": "Your **donation to the jumble sale** caused real pain at the trestle table. The woman in the robe has invited you to try again, with something properly small.",
    "options": [
        {
            "label": "Give a single button",
            "description": "Chipped, ideally",
            "critical_success": "The button is so deeply humble that it gets its own cushion and you are forgiven for everything.",
            "success": "She accepts the button with a warm smile. Your name is clear.",
            "mild_success": "She accepts it, though it has four holes, which is rather a lot.",
            "mild_failure": "It's a nice button. Too nice.",
            "failure": "It comes off your best coat, which they notice and mind.",
            "critical_failure": "It turns out to be antique. There's an outcry and a leaflet.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Work the stall",
            "description": "Give your time, badly",
            "critical_success": "You undercharge everyone with such apology that the stall sells out and they adore you.",
            "success": "A pleasant afternoon of beige and small change, and all is forgiven.",
            "mild_success": "You sell two saucers and price a third too boldly.",
            "mild_failure": "You mention what something is really worth.",
            "failure": "You sell the trestle table.",
            "critical_failure": "You shout 'bargain' and the whole cult has to sit down.",
            "effects": {"social": "+M", "health": "+XS"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Buy something instead",
            "description": "Support them quietly",
            "critical_success": "You choose the ugliest saucer with such humility that they give it you free, with a slice of plain cake.",
            "success": "You pay a few coins for a chipped mug and all is forgiven.",
            "mild_success": "You buy a lidless teapot. She looks only slightly pained.",
            "mild_failure": "You pick the one nice thing on the table and they're hurt you noticed it.",
            "failure": "You pay far too much and refuse the change, which is showing off.",
            "critical_failure": "You buy the whole stall in one grand gesture, to general horror.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": -190,
            },
        },
    ],
}
