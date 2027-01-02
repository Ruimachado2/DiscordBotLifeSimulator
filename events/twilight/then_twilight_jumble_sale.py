# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_twilight_jumble_sale [twilight/after_twilight_jumble_sale.py]: visit_the_buyers on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_twilight_jumble_sale, when "visit_the_buyers" went badly.

EVENT = {
    "id": "then_twilight_jumble_sale",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_twilight_jumble_sale",
        "option": "visit_the_buyers",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "title": "The Loan Scheme",
    "description": "**Calling on the jumble sale buyers did not get your things back.** The vicar, who hates to see bad feeling, proposes a village library of objects: everyone lends, everyone borrows, nobody says 'mine'.",
    "options": [
        {
            "label": "Join and borrow",
            "description": "Visit your own teapot",
            "critical_success": "Thanks to a lucky mix-up, half your things come round to you and are never asked for again.",
            "success": "You have your old clock for a fortnight. Bliss.",
            "mild_success": "You borrow your own cushion.",
            "mild_failure": "You get somebody else's colander.",
            "failure": "There's a waiting list for your own slippers.",
            "critical_failure": "You're fined for returning your own vase late.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Run the desk",
            "description": "Stamp and smile",
            "critical_success": "You run it so warmly that half the village drops in just to see you, bearing cake.",
            "success": "A pleasant week of tickets and gossip.",
            "mild_success": "It's busy and your feet ache.",
            "mild_failure": "The first buyer comes in and talks for three hours.",
            "failure": "You lose the ledger.",
            "critical_failure": "The stamp leaks over somebody's wedding album.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Say let them keep it",
            "description": "Things are only things",
            "critical_success": "You mean it, too. You feel lighter than you have in years, and the buyers send round a hamper.",
            "success": "A weight lifts.",
            "mild_success": "You mean it on most days.",
            "mild_failure": "You see your own lamp in a window.",
            "failure": "The vicar puts your noble speech in the parish newsletter, misquoted.",
            "critical_failure": "You're held up as an example and asked to give away the sideboard.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 15},
            "conduct": "kind",
        },
    ],
}
