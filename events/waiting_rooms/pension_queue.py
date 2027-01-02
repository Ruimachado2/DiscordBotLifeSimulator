# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_clipboard_duty [waiting_rooms/clipboard_duty.py]: challenge_for_leadership on a win (in 5 to 14 days)
# --- End of story links ---

# The Early Birds

EVENT = {
    "id": "wait_pension_queue",
    "stages": ["senior"],
    "title": "The Early Queue",
    "description": "The surgery opens at eight. You arrive at quarter past six and there's already a queue of folding stools. Their leader has a clipboard.",
    "options": [
        {
            "label": "Challenge for leadership",
            "description": "That clipboard could be yours.",
            "critical_success": "You take over peacefully, with a flask of tea. The clipboard is yours and they're relieved.",
            "success": "You win the vote and change the rules about the stools.",
            "mild_success": "You're made deputy, with a biro.",
            "mild_failure": "Your idea has to wait until someone's hip is fixed.",
            "failure": "You're sent to the back of the queue.",
            "critical_failure": "Your name is crossed off the clipboard, and it's as if you never existed.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "difficulty": "hard",
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Bring a flask and join",
            "description": "If you can't beat them, join them.",
            "critical_success": "Your tea is so good that you're moved to the front by popular demand.",
            "success": "You're in by ten past eight, with three new friends.",
            "mild_success": "You get the last appointment before lunch.",
            "mild_failure": "Your stool sinks into the flower bed.",
            "failure": "Your flask leaks into the leader's shoe.",
            "critical_failure": "You doze off on your stool and the queue goes round you.",
            "effects": {"social": "+S", "health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Come back later",
            "description": "Bed is warm.",
            "critical_success": "You stroll in at noon into a cancellation, having slept beautifully.",
            "success": "You get an appointment next week. Fine.",
            "mild_success": "You get one in a month.",
            "mild_failure": "All appointments are gone, including next year's.",
            "failure": "You're told to try again at six.",
            "critical_failure": "You're told that your ailment may well have cleared up by the time they can fit you in. It hasn't.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Run it the salon way",
            "description": "You've won the best chair at the salon. This is easy.",
            "critical_success": "By nine the queue has its own rules, a list of who makes the tea and you as president for life.",
            "success": "Two votes and a biscuit later, you're at the front.",
            "mild_success": "You get the second spot, and a nod they don't want to give.",
            "mild_failure": "Somebody here goes to your salon and tells them what you're like.",
            "failure": "The clipboard man has heard of you and is ready.",
            "critical_failure": "They vote against you before you've even sat down.",
            "conditions": {
                "happened": [
                    {
                        "event": "hair_blue_rinse",
                        "option": "claim_the_window_chair",
                        "outcome": "big_win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
