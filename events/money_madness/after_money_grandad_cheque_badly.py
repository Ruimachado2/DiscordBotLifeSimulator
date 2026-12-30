# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_grandad_cheque [money_madness/grandad_cheque.py]: ring_grandad_and_ask_for_the_money_by_bank_transfer on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_grandad_cheque, when "ring_grandad_and_ask_for_the_money_by_bank_transfer" went badly.

EVENT = {
    "id": "after_money_grandad_cheque_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_grandad_cheque",
        "option": "ring_grandad_and_ask_for_the_money_by_bank_transfer",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Cheque Waits",
    "description": "Ringing Grandad about a **bank transfer** got you no money, and the paper cheque is still dated next March. Now someone at the door offers to 'cash it early for a small consideration'.",
    "options": [
        {
            "label": "Turn them away",
            "description": "Good things wait",
            "critical_success": "You shut the door, and later find a note from Grandad tucked in the card: there's a second, undated banknote.",
            "success": "You send them off and put the cheque safely away. You feel very grown up.",
            "mild_success": "They go, but you now check on the cheque hourly.",
            "mild_failure": "They leave a card, and another, and another.",
            "failure": "In the fuss you misplace the cheque for a frantic afternoon.",
            "critical_failure": "You slam the door on the envelope and tear it, then tape it with shaking hands.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Visit Grandad instead",
            "description": "Go in person, mention nothing",
            "critical_success": "A lovely day about bins and biscuits, and he slips you real notes at the door without being asked.",
            "success": "He's delighted to see you and presses bus fare and then some into your hand.",
            "mild_success": "You have a nice time and come home with a jar of mint humbugs.",
            "mild_failure": "You mention the cheque within a minute.",
            "failure": "He thinks you're after his clock.",
            "critical_failure": "You sit on his glasses and pay for new ones.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take the quick cash",
            "description": "What could go wrong",
            "critical_success": "By astonishing luck they're honest, a bit lost and pay the whole amount with a bunch of flowers.",
            "success": "You get most of it in cash and ask no questions.",
            "mild_success": "You get half. The consideration was not small.",
            "mild_failure": "They pay you in vouchers for the vape shop.",
            "failure": "They take the cheque and give you a 'receipt' on a napkin.",
            "critical_failure": "You pay a fee up front and they vanish with it, leaving the scent of mint.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
                "mild_success": "+XS",
                "mild_failure": "+XS",
            },
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
