# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_ticket_four_hundred [post_office/ticket_four_hundred.py]: open_a_side_queue on a win (in 5 to 14 days)
# --- End of story links ---

# The Queue That Stayed

EVENT = {
    "id": "post_queue_that_stayed",
    "after": {
        "event": "post_ticket_four_hundred",
        "option": "open_a_side_queue",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "once": True,
    "title": "The Queue That Stayed",
    "description": "The second queue you started at the post office never went away. It now has members, a rota and a flask, and they'd like a word with their founder.",
    "options": [
        {
            "label": "Give a short speech",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_grand_reopening",
                                "option": "cut_the_ribbon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'That's who cut the ribbon,' they whisper. A warm speech, warmly stood for.",
                    "failure": "'Cuts one ribbon and thinks they're somebody,' they say, and send you to the back.",
                },
            ],
            "description": "A founder's duty.",
            "critical_success": "Grown people weep. You're made Life President, with first place in every queue in town.",
            "success": "A warm speech, warmly stood for, in an orderly line.",
            "mild_success": "They listen, while keeping their places.",
            "mild_failure": "You go on so long that someone's parcel goes out of date.",
            "failure": "They don't believe it was you. You're sent to the back.",
            "critical_failure": "You say queues are silly. In front of them.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Sell numbered tickets",
            "description": "A queue this good is worth something.",
            "critical_success": "You sell the lot, and a collector pays a silly amount for number one, to be framed.",
            "success": "A tidy little profit and a very well-organised Tuesday.",
            "mild_success": "You sell two, one to yourself by mistake, but still come out ahead.",
            "mild_failure": "Nobody will pay to stand up.",
            "failure": "You've printed everyone the number 7.",
            "critical_failure": "The postmistress finds out, and the refunds come to more than you took.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "critical_success_effects": {"money": 200},
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Slip away to the other window",
            "description": "You only wanted stamps.",
            "critical_success": "Out of pure respect they let you through both queues at once.",
            "success": "You post your letter and leave. They don't notice.",
            "mild_success": "You're spotted, and applauded all the way out.",
            "mild_failure": "The other window shuts as you reach it.",
            "failure": "Your own queue turns you away for not having a ticket.",
            "critical_failure": "They follow you home, in order.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
