# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   life_replacing_cards [life_admin/replacing_cards.py]: any option except cancel_everything_at_once on a loss (in 2 days); cancel_everything_at_once (in 2 days)
# --- End of story links ---

# Part one: the wallet is gone.

EVENT = {
    "id": "life_lost_wallet",
    "weight": 0.8,
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Pocket, Other Pocket",
    "description": "Your wallet has gone. You've patted yourself down eleven times. It isn't in the fridge, and you checked the fridge twice.",
    "options": [
        {
            "label": "Retrace your whole day",
            "description": "Every step.",
            "critical_success": "A stranger hands it back with more in it than you left.",
            "success": "It's on the bus seat, untouched.",
            "mild_success": "It's at the chip shop, a little greasy.",
            "mild_failure": "You find the receipts but not the wallet.",
            "failure": "No sign. Someone has had a lovely time with your money.",
            "critical_failure": "You retrace it so faithfully you lose your keys too.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "critical_failure": "-L",
                "failure": "-M",
                "mild_failure": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_followup": {"event": "life_replacing_cards", "in_days": 2},
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Cancel everything at once",
            "description": "Better safe.",
            "critical_success": "All cancelled, and the bank is so impressed it gives you a gift.",
            "success": "All cancelled in ten minutes.",
            "mild_success": "All cancelled. Then you find an old card that still works.",
            "mild_failure": "All cancelled, after a small spend you didn't make.",
            "failure": "Hours on hold, and the thief was quicker.",
            "critical_failure": "You cancel your own phone, gym and, somehow, your birthday.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
                "failure": "-S",
                "mild_failure": "-XS",
            },
            "followup": {"event": "life_replacing_cards", "in_days": 2},
            "failure_followup": {"event": "life_replacing_cards", "in_days": 2},
            "money_gained": {
                "critical_success": "+S",
            },
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Put up posters",
            "description": "REWARD: ONE BISCUIT.",
            "critical_success": "Returned, and the finder becomes a friend.",
            "success": "Returned within the hour.",
            "mild_success": "It comes back, minus the loose change.",
            "mild_failure": "Someone returns it, empty, and eats the biscuit.",
            "failure": "The posters are taken down as litter.",
            "critical_failure": "People bring you other wallets. You're questioned about them.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "failure_followup": {"event": "life_replacing_cards", "in_days": 2},
            "checks": {
                "social": 1,
            },
            "money_lost": {
                "critical_failure": "-M",
                "failure": "-M",
                "mild_failure": "-S",
            },
        },
    ],
}
