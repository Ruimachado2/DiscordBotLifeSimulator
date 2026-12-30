# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_grandad_cheque [money_madness/grandad_cheque.py]: ring_grandad_and_ask_for_the_money_by_bank_transfer on a win (in 2 to 8 days)
# May book:
#   then_money_grandad_cheque [money_madness/then_money_grandad_cheque.py]: send_him_a_penny_back on a win (in 2 to 8 days)
# --- End of story links ---

# Follows money_grandad_cheque, when "ring_grandad_and_ask_for_the_money_by_bank_transfer" went well.

EVENT = {
    "id": "after_money_grandad_cheque",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_grandad_cheque",
        "option": "ring_grandad_and_ask_for_the_money_by_bank_transfer",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Grandad Discovers Banking",
    "description": "Since you talked Grandad into **sending money by bank transfer**, he has not stopped. Your phone pings at dawn: one penny, with the message HELLO.",
    "options": [
        {
            "label": "Teach him to send messages",
            "description": "Messages are free. Pennies are not the post.",
            "critical_success": "He picks it up at once, and sends a kind note with a proper present of money to say thank you.",
            "success": "He sends his first real message. It says HELLO.",
            "mild_success": "He gets the hang of it, mostly in capitals.",
            "mild_failure": "He sends you forty photographs of the sky.",
            "failure": "He replies to your lesson with another penny.",
            "critical_failure": "He sets up a group with everyone he has ever met, and you in charge.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send him a penny back",
            "description": "With your own message. Start a chat.",
            "critical_success": "It becomes a cherished ritual, and his next reply arrives with rather more than a penny.",
            "success": "You swap pennies and tiny news all week.",
            "mild_success": "He is delighted, and sends two.",
            "mild_failure": "He thinks you are returning his gift and sulks.",
            "failure": "The bank rings to ask what's going on.",
            "critical_failure": "The bank freezes your account for suspicious pennies, with a charge to unfreeze it.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Go round with a cake",
            "description": "Some things are better in person.",
            "critical_success": "You spend a golden afternoon hearing stories that nobody has heard in years.",
            "success": "Tea, cake and a very good chat.",
            "mild_success": "A nice visit, with a long interlude about hedges.",
            "mild_failure": "He is out, showing his phone to a man at the shop.",
            "failure": "He makes you watch him send pennies for two hours.",
            "critical_failure": "You sit on the cake on the bus.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
