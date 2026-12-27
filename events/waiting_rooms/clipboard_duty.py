# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_pension_queue [waiting_rooms/pension_queue.py]: challenge_for_leadership on a win (in 5 to 14 days)
# May book:
#   wait_hedge_ruling [waiting_rooms/hedge_ruling.py]: settle_it_with_a_ruling on a win (in 4 to 10 days)
# --- End of story links ---

# Clipboard Duty

EVENT = {
    "id": "wait_clipboard_duty",
    "stages": ["senior"],
    "after": {
        "event": "wait_pension_queue",
        "option": "challenge_for_leadership",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "title": "Clipboard Duty",
    "description": "Ever since your rise in the surgery queue, you've been expected to help run it. It's raining, it isn't yet seven, and two stools are claiming to be first.",
    "options": [
        {
            "label": "Settle it with a ruling",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_bingo_regulars",
                                "option": "give_them_the_full_patter",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You use your bingo voice. Both stools sit down at once.",
                    "failure": "You slip into bingo calls, and someone snatches the clipboard at 'two fat ladies'.",
                }
            ],
            "description": "Be firm and fair.",
            "critical_success": "Your ruling is so wise that people bring you disputes about hedges.",
            "success": "Both stools accept it. Order is restored.",
            "mild_success": "One accepts it. The other accepts it loudly.",
            "mild_failure": "Both now think you're on the other one's side.",
            "failure": "The clipboard is snatched from you.",
            "critical_failure": "Your own stool is moved to the gutter by popular vote.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Hand round your flask",
            "description": "Tea ends wars.",
            "critical_success": "The two stools are planning a holiday together by eight.",
            "success": "Tea all round and nobody remembers the quarrel.",
            "mild_success": "There's enough for one of them. Negotiations continue.",
            "mild_failure": "You've sugared it, and one of them can't have sugar.",
            "failure": "You drop the lid in a puddle and the queue watches it go.",
            "critical_failure": "You pour a full cup into the clipboard.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hand in your clipboard",
            "description": "Let someone else have power.",
            "critical_success": "They present you with a cushion for your service.",
            "success": "You go back to the ranks with a light heart.",
            "mild_success": "They let you go, after a short and rambling speech.",
            "mild_failure": "Nobody will take it, so you still have it.",
            "failure": "Your successor sends you to the back.",
            "critical_failure": "The queue collapses without you and they all blame you.",
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
