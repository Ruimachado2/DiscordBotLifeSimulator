# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_two_seats [sports_and_competitions/two_seats.py]: argue_you_share_a_bottom on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sport_two_seats, when "argue_you_share_a_bottom" went well.

EVENT = {
    "id": "after_sport_two_seats",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_two_seats",
        "option": "argue_you_share_a_bottom",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["item_season_ticket", "mut_second_head"]},
    "title": "One Ticket, Two Heads",
    "description": "Your stand at the turnstile, where you argued that **two heads can share one seat**, has made legal history. Now the man at the cinema wants you to settle the question of popcorn.",
    "options": [
        {
            "label": "Argue it's one stomach",
            "description": "You've argued about bodies before.",
            "critical_success": "He's so dazzled that you get a giant bucket, free, for life.",
            "success": "One bucket, two mouths. He can't argue with that.",
            "mild_success": "He allows one bucket, but charges for the second straw.",
            "mild_failure": "He calls over a woman with a laminator.",
            "failure": "He measures both mouths and bills accordingly.",
            "critical_failure": "Gary says he wants sweet popcorn and you want salty. You're charged twice and thrown out.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": -60,
            },
        },
        {
            "label": "Let Gary argue it",
            "description": "It's his popcorn too.",
            "critical_success": "Gary speaks so movingly that the whole queue applauds and you both get in free.",
            "success": "Gary does well. You nod proudly beside him.",
            "mild_success": "Gary wins the popcorn but loses the drink.",
            "mild_failure": "Gary gets distracted by the trailers.",
            "failure": "Gary gives in on everything at once.",
            "critical_failure": "Gary announces he's a separate customer who has been sneaking in for weeks.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Just pay for two",
            "description": "Pay, and avoid another argument.",
            "critical_success": "The second bucket wins the lucky ticket and there's cash at the bottom.",
            "success": "Two buckets, no arguments, a lovely film.",
            "mild_success": "It costs more, but Gary is thrilled.",
            "mild_failure": "Gary finishes his and starts on yours.",
            "failure": "Gary chews all through the quiet bit.",
            "critical_failure": "Gary sneezes popcorn over three rows and you're both asked to leave.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
    ],
}
