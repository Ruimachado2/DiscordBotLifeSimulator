# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   life_lost_wallet [life_admin/lost_wallet.py]: any option except cancel_everything_at_once on a loss (in 2 days); cancel_everything_at_once (in 2 days)
# --- End of story links ---

# Part two: replacing what was in it.

EVENT = {
    "id": "life_replacing_cards",
    "followup_only": True,
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Proof That You Exist",
    "description": "To replace your cards you need proof of who you are. The proof was in your wallet. So was the other proof.",
    "options": [
        {
            "label": "Queue at the council",
            "description": "Take a gas bill.",
            "critical_success": "Sorted, and they find some money they owed you.",
            "success": "Sorted in one visit, which has never happened.",
            "mild_success": "Sorted, on the third window.",
            "mild_failure": "You get a temporary card: a note saying 'probably'.",
            "failure": "Your bill is one day too old. Start again.",
            "critical_failure": "You're issued a card in the name of a Mr Gravy.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
            "standing": {
                "critical_failure": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Get a friend to speak for you",
            "key": "get_a_friend_to_vouch",
            "description": "Somebody knows you.",
            "critical_success": "Your friend speaks for you so movingly that the clerk cries.",
            "success": "Your friend says lovely things about you. You exist again.",
            "mild_success": "Your friend speaks for you, for the price of lunch.",
            "mild_failure": "Your friend speaks for you, but doesn't sound very sure.",
            "failure": "Your friend doesn't turn up.",
            "critical_failure": "Your friend can't remember your middle name and alerts security.",
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Live on cash from a jar",
            "description": "Who needs cards?",
            "critical_success": "You're so careful you end up well ahead.",
            "success": "You spend far less than usual.",
            "mild_success": "It works, slowly.",
            "mild_failure": "You pay for everything in tiny coins and are disliked.",
            "failure": "You run out halfway through the week.",
            "critical_failure": "You drop the jar in a shop. Coins everywhere, then gone.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {"critical_failure": -150},
            "money_gained": {
                "success": "+S",
                "critical_success": "+M",
            },
        },
    ],
}
