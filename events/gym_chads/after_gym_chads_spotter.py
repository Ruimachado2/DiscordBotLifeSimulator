# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gym_chads_spotter [gym_chads/spotter.py]: let_winston_spot_you on a win (in 2 to 8 days)
# --- End of story links ---

# Follows gym_chads_spotter, when "let_winston_spot_you" went well.

EVENT = {
    "id": "after_gym_chads_spotter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["item_gym"],
    },
    "after": {
        "event": "gym_chads_spotter",
        "option": "let_winston_spot_you",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Your Turn to Help",
    "description": "Big Winston helped you lift more than usual, and now he'd like the favour returned. Not with a barbell. He has to **thread a needle**, and he's frightened.",
    "options": [
        {
            "label": "Help him properly",
            "key": "spot_him_properly",
            "description": "Stay close, whisper 'beautiful'",
            "critical_success": "He threads it first go and weeps with joy. He sews you a cushion that says SQUAT HAPPENS.",
            "success": "He gets there on the fifth try. You've never seen him prouder.",
            "mild_success": "He threads it, then loses the needle.",
            "mild_failure": "You breathe too hard and blow the thread about.",
            "failure": "You look away at the crucial moment. He feels it.",
            "critical_failure": "He pricks his thumb and faints on top of you.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "standing": {
                "critical_success": {"gym_chads": "+2"},
                "success": {"gym_chads": "+1"},
                "critical_failure": {"gym_chads": "-1"},
            },
        },
        {
            "label": "Teach him to sew",
            "description": "Give a chad a button",
            "critical_success": "He's a natural. Soon the whole gym is mending socks, and they pay you for lessons.",
            "success": "He sews a button on. It's a very good button.",
            "mild_success": "He sews the button to his vest and his shorts together.",
            "mild_failure": "His stitches are so tight that the cloth gives up.",
            "failure": "You can't remember how to tie the knot at the end. It all comes undone.",
            "critical_failure": "He sews your sleeve to the sofa and then pulls, with all his might.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Just do it for him",
            "description": "It's one tiny hole",
            "critical_success": "You thread it in a flash. He thinks you're magic and tells the town.",
            "success": "Done in a second. He's grateful and a little relieved.",
            "mild_success": "Done, but he wanted to learn.",
            "mild_failure": "It takes you seventeen goes, and he counts.",
            "failure": "You can't do it either. You sit in silence together.",
            "critical_failure": "He says you've taken his moment, and is gently, thoroughly sad about it.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"gym_chads": "-1"}},
        },
    ],
}
