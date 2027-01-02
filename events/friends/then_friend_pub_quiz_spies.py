# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_friend_pub_quiz_spies [friends/after_friend_pub_quiz_spies.py]: eat_the_beer_mat on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_friend_pub_quiz_spies, when "eat_the_beer_mat" went well.

EVENT = {
    "id": "then_friend_pub_quiz_spies",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_friend_pub_quiz_spies",
        "option": "eat_the_beer_mat",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Trusted Mouth",
    "description": "The Retired Gentlemen have heard how you **kept their secret by eating it**, or some of it. A walking stick taps at your window. 'We've something that must not fall into the wrong hands,' says its owner. 'Can you hold it till Friday?'",
    "options": [
        {
            "label": "Guard the envelope",
            "description": "Do not look. Do not eat.",
            "critical_success": "You hand it back spotless on Friday and they reward you with the quiz league's secret biscuit fund.",
            "success": "Safe and sealed. A solemn handshake all round.",
            "mild_success": "It's safe, though one corner is a bit wet from your tea.",
            "mild_failure": "You hide it so well that you nearly never find it.",
            "failure": "Your curiosity wins. It's a knitting pattern, and they can tell.",
            "critical_failure": "It goes in the wash. So does the trust.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Set a decoy",
            "description": "Make a fake to fool anyone who's watching.",
            "critical_success": "Three spies from a rival quiz team fall for it, and the Gentlemen buy you supper.",
            "success": "The fake disappears. The real one is safe.",
            "mild_success": "Only one person is fooled, and it's the milk delivery.",
            "mild_failure": "You mix up the fake with the real one for a worrying hour.",
            "failure": "Nobody comes for either. You feel silly.",
            "critical_failure": "You hand them back the fake. It's your shopping list, and they read it very seriously.",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Politely decline",
            "description": "Your jaw needs a rest.",
            "critical_success": "They admire your wisdom and make you a Friend of the Gentlemen, with no duties at all.",
            "success": "They nod and tap away into the dusk.",
            "mild_success": "They accept, but look up at your windows as they go.",
            "mild_failure": "They think this is a secret way of saying yes.",
            "failure": "They leave it under your mat regardless.",
            "critical_failure": "They decide you know too much and follow you to the shops, badly.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
