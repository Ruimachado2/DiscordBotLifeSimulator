# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_queue_that_stayed [post_office/side_queue.py]: open_a_side_queue on a win (in 5 to 14 days)
# --- End of story links ---

# Ticket Number Four Hundred

EVENT = {
    "id": "post_ticket_four_hundred",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Ticket Number Four Hundred",
    "description": "You've come to post one small thing. You're holding ticket 400, the sign says 12, and there is one window open.",
    "options": [
        {
            "label": "Wait it out",
            "description": "You have a bun and no plans.",
            "critical_success": "Everyone ahead of you suddenly gives up, so you're served in minutes. You also win the monthly raffle for patient customers.",
            "success": "You wait, you post, you leave with the deep calm of a monk.",
            "mild_success": "You get served just as the blind comes down. Your parcel goes, your afternoon is gone.",
            "mild_failure": "You reach the window and the stamps have run out.",
            "failure": "You nod off and miss your number. The next one is 812.",
            "critical_failure": "You're locked in overnight and share a sack of junk mail with a mouse.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
                "intelligence": "+XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_save_the_post_office",
                                "outcome": "big_win",
                            },
                        ],
                    },
                    "success": "The postmistress spots the saviour of the post office and waves you to the front.",
                    "failure": "The postmistress is too busy to spot you, hero or not. You nod off and miss your number.",
                },
            ],
        },
        {
            "label": "Open a side queue",
            "description": "Stand by the other window looking certain.",
            "critical_success": "A second clerk appears, awed by your confidence, and serves you first. The town talks of it for weeks.",
            "success": "Eight people follow you, the window opens and you're out in five minutes.",
            "mild_success": "The window opens, but someone nips in ahead of you.",
            "mild_failure": "The window is painted on.",
            "failure": "Your queue is declared illegal and broken up. You lose your place in the real one.",
            "critical_failure": "The two queues go to war with rolled-up padded envelopes, and you're blamed by both.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Chat to number 399",
            "description": "Nobody likes to be bored alone.",
            "critical_success": "399 is delightful, gives you a tip about a bargain and buys your stamps out of sheer goodwill.",
            "success": "You swap recipes and the time flies.",
            "mild_success": "Pleasant, though you now know a lot about a hip.",
            "mild_failure": "399 has no intention of stopping, ever.",
            "failure": "399 takes offence at your views on second class.",
            "critical_failure": "399 swaps tickets with you while you're not looking. Yours is now 940.",
            "difficulty": "easy",
            "effects": {
                "social": "+M",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
        },
    ],
}
