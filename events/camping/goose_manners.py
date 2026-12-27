# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_geese_on_pitch_four [camping/geese_on_pitch_four.py]: offer_them_the_pitch on a win (in 5 to 14 days)
# --- End of story links ---

# The Geese Remember Your Manners

EVENT = {
    "id": "camp_goose_manners",
    "faction": "geese",
    "conditions": {
        "flags": ["-wanted_geese"],
    },
    "after": {
        "event": "camp_geese_on_pitch_four",
        "option": "offer_them_the_pitch",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "once": True,
    "title": "A Delegation With Your Name On It",
    "description": "A small delegation of geese is at your gate with a sealed envelope. Word has reached them that somebody at Buttercup Meadows gave up a pitch without a fuss.",
    "options": [
        {
            "label": "Accept the envelope",
            "description": "With both hands, and a small bow.",
            "critical_success": "It's a lifetime pitch permit, stamped in gold, and a handsome sum for your trouble that day.",
            "success": "Inside is a little money and a card reading ADEQUATE HUMAN. High praise.",
            "mild_success": "It's a voucher for bread, which you already have.",
            "mild_failure": "It's a form. They wait while you fill it in, twice.",
            "failure": "You open it upside down and they take it back.",
            "critical_failure": "It's the pitch fee from that night, which they've decided you owe.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Invite them in",
            "description": "Manners got you this far.",
            "critical_success": "They stay ten polite minutes, admire your kettle and declare your house under their protection for the afternoon.",
            "success": "Tea is taken. Nothing is broken. This is a triumph.",
            "mild_success": "They come as far as the mat.",
            "mild_failure": "They inspect every room and make notes.",
            "failure": "One of them finds the bread bin.",
            "critical_failure": "They like it so much that they hold their next meeting there, and you're not invited.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Decline, politely",
            "description": "No gifts, no ties.",
            "critical_success": "They're so impressed by your modesty that they salute, which you didn't know they could.",
            "success": "They accept your refusal gravely and march off.",
            "mild_success": "They leave the envelope on the wall anyway.",
            "mild_failure": "They ask you to decline again, more slowly.",
            "failure": "Refusing was rude. They honk about it at dawn.",
            "critical_failure": "They remember this instead of the other thing.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
