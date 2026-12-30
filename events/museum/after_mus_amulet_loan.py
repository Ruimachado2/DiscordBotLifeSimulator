# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_amulet_loan [museum/amulet_loan.py]: wear_it_all_day on a loss (in 2 to 8 days)
# May book:
#   then_mus_amulet_loan [museum/then_mus_amulet_loan.py]: make_your_own_counter_charm on a win (in 2 to 8 days)
# --- End of story links ---

# Follows mus_amulet_loan, when "wear_it_all_day" went badly.

EVENT = {
    "id": "after_mus_amulet_loan",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mus_amulet_loan",
        "option": "wear_it_all_day",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Luck Runs On",
    "description": "Ever since you wore the museum's **LUCKY (UNVERIFIED) tooth**, you have had the strong impression that it verified something: that it isn't. The bad luck seems to have come home with you.",
    "options": [
        {
            "label": "Ask the museum to take it off you",
            "description": "Surely there is a form for bad luck.",
            "critical_success": "The handling desk performs a small, solemn stamping, and you feel luck flood back. They even give you a voucher.",
            "success": "A stamp, a signature and you are declared ordinary.",
            "mild_success": "They remove most of it and keep a copy on file.",
            "mild_failure": "The form has a mistake and you must start again.",
            "failure": "The stamp pad explodes on your sleeve.",
            "critical_failure": "The desk catches it from you, and they blame you all afternoon.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Make your own counter-charm",
            "description": "Horseshoe, clover, lucky pants.",
            "critical_success": "It works so well that you find a note in the road on the way to the shop.",
            "success": "A quiet, unremarkable day. Bliss.",
            "mild_success": "Your toast still falls, but it falls nicely.",
            "mild_failure": "The horseshoe falls on your foot.",
            "failure": "The clover was nettles.",
            "critical_failure": "The charm and the curse join forces, and your kettle gives up.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stay in bed until it passes",
            "description": "Nothing can trip you in bed.",
            "critical_success": "You sleep magnificently and wake up fresh as paint, luck restored.",
            "success": "A safe, snug day.",
            "mild_success": "Safe, apart from one spilt cocoa.",
            "mild_failure": "The bed makes a noise you don't like.",
            "failure": "You roll out in your sleep.",
            "critical_failure": "The ceiling drips on you, only you, all day.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
