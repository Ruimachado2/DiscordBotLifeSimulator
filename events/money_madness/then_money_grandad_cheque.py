# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_money_grandad_cheque [money_madness/after_money_grandad_cheque.py]: send_him_a_penny_back on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_money_grandad_cheque, when "send_him_a_penny_back" went well.

EVENT = {
    "id": "then_money_grandad_cheque",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_money_grandad_cheque",
        "option": "send_him_a_penny_back",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Penny Letters",
    "description": "You and Grandad keep sending each other pennies through the bank. This time he has sent **a penny with a riddle** in the message, and is clearly waiting for your answer.",
    "options": [
        {
            "label": "Solve the riddle",
            "description": "Think hard",
            "critical_success": "You crack it, and the prize he's been saving for the winner is far more than a penny.",
            "success": "You get it, and he sends a row of happy faces by mistake.",
            "mild_success": "You get half of it. He sends a clue.",
            "mild_failure": "You guess 'a hedge'. It isn't.",
            "failure": "You puzzle all night and it was 'a penny'.",
            "critical_failure": "You answer so rudely wrong that he stops the pennies for a week.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send one back",
            "description": "Give as good as you get",
            "critical_success": "Your riddle keeps him happily puzzled for days, and he says he hasn't had such fun in years.",
            "success": "He loves it.",
            "mild_success": "He solves it at once, but pretends not to.",
            "mild_failure": "He answers a different riddle.",
            "failure": "He rings the bank for help.",
            "critical_failure": "He takes it as a real question and becomes very worried about you.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "conduct": "kind",
        },
        {
            "label": "Suggest a puzzle book",
            "description": "Do it without the bank",
            "critical_success": "You do the puzzles together every week, and they are the best afternoons you've had.",
            "success": "He's delighted with it.",
            "mild_success": "He does the easy ones in pen.",
            "mild_failure": "He sends you photographs of every page.",
            "failure": "He thinks you're tired of his pennies.",
            "critical_failure": "He fills it in with your name and posts it back.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-XS",
            },
        },
    ],
}
