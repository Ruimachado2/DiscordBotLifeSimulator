# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_save_the_post_office [post_office/save_the_post_office.py]: collect_signatures on a win (in 6 to 15 days); march_on_the_council on a big win (in 6 to 15 days)
# --- End of story links ---

# The Grand Reopening

EVENT = {
    "id": "post_grand_reopening",
    "after": [
        {
            "event": "post_save_the_post_office",
            "option": "collect_signatures",
            "outcome": "win",
            "in_days": [6, 15],
        },
        {
            "event": "post_save_the_post_office",
            "option": "march_on_the_council",
            "outcome": "big_win",
            "in_days": [6, 15],
        },
    ],
    "once": True,
    "title": "The Grand Reopening",
    "description": "The post office is staying, and the postmistress is having a Grand Reopening to celebrate never having closed. There is a ribbon, and she is looking straight at you again.",
    "options": [
        {
            "label": "Cut the ribbon",
            "description": "With the big scissors.",
            "critical_success": "One perfect snip. The crowd roars and a hat goes round for the hero of the post.",
            "success": "Snip. Applause. A sausage roll.",
            "mild_success": "It takes three goes, but they cheer the third.",
            "mild_failure": "The scissors are as blunt as the counter pen.",
            "failure": "You cut the postmistress's scarf.",
            "critical_failure": "You cut the cable to the scales, who never forgive you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Ask for one thing to be fixed",
            "description": "While you've got them all here.",
            "critical_success": "They fix the pen, the second window and the queue. Nobody thought it could be done.",
            "success": "A second window will open on Fridays. A legacy.",
            "mild_success": "They put up a sign saying they're looking into it.",
            "mild_failure": "The postmistress says you're never satisfied.",
            "failure": "Somehow the one window they had is now closed for improvements.",
            "critical_failure": "Your speech sounds like you want the parcel locker back.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Stand at the back with a bun",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_queue_that_stayed",
                                "option": "give_a_short_speech",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The queue you founded has turned out in order, and they pass the first bun back to you.",
                    "failure": "The queue you founded hands you the bunting to take down, one at a time.",
                },
            ],
            "description": "You've done your bit.",
            "critical_success": "The postmistress finds you anyway and hands you a year's free stamps and the last iced bun.",
            "success": "A very good bun, earned.",
            "mild_success": "The bun is mostly bread.",
            "mild_failure": "Somebody else takes the credit, loudly.",
            "failure": "You're handed the bunting to take down.",
            "critical_failure": "A gust wraps you in the ribbon and you're opened along with the shop.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
                "stress": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
