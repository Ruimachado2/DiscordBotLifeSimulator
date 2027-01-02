# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   crisis_day_in_court [crisis/day_in_court.py]: pay_for_the_deckchair on a win (in 2 to 8 days)
# --- End of story links ---

# Follows crisis_day_in_court, when "pay_for_the_deckchair" went well.

EVENT = {
    "id": "after_crisis_day_in_court",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "crisis_day_in_court",
        "option": "pay_for_the_deckchair",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Friend of the Deckchairs",
    "description": "You paid for the missing deckchair and settled the whole business like a grown-up. The seaside has noticed. An old attendant in a striped blazer wants you to **help fold the chairs** at the end of the day.",
    "options": [
        {
            "label": "Lend a hand",
            "description": "Sixty chairs and one way to do it.",
            "critical_success": "You fold like you've done it all your life. He pays you and tells you the secret, which is mostly in the wrists.",
            "success": "A breezy afternoon's work, paid in cash and ice cream.",
            "mild_success": "You fold forty and trap a finger.",
            "mild_failure": "One chair folds you.",
            "failure": "The wind takes the lot down the beach.",
            "critical_failure": "You fold one wrongly, and someone very seriously reminds you about the missing deckchair.",
            "effects": {"money": "+S", "fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Just sit in one",
            "description": "You've done your part.",
            "critical_success": "He brings you tea, the sun comes out, and nothing troubles you until dusk.",
            "success": "A lovely long sit with the sound of the sea.",
            "mild_success": "A pleasant sit, then he wants the hire fee.",
            "mild_failure": "It drizzles.",
            "failure": "A seagull takes your chips and your dignity.",
            "critical_failure": "You nod off and the chair goes out with the tide. Again.",
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"mild_success": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Teach the police",
            "key": "report_the_folding",
            "description": "Those police officers need help.",
            "critical_success": "You teach the whole station to fold a deckchair, and they're so grateful they refund your deckchair money and more.",
            "success": "Inspector Dimmock is enormously thankful. He'd been worried for days.",
            "mild_success": "They get it at the sixth go.",
            "mild_failure": "They ask to see your licence to teach.",
            "failure": "Somebody's thumb is caught, and it's evidence now.",
            "critical_failure": "You're held as a suspiciously good folder.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
