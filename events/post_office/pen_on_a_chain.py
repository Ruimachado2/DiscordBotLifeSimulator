# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_post_pen_on_a_chain [post_office/after_post_pen_on_a_chain.py]: make_it_work on a loss (in 2 to 8 days)
#   after_post_pen_on_a_chain_well [post_office/after_post_pen_on_a_chain_well.py]: make_it_work on a win (in 2 to 8 days)
# --- End of story links ---

# The Pen on a Chain

EVENT = {
    "id": "post_pen_on_a_chain",
    "stages": ["adult", "senior"],
    "title": "The Pen on a Chain",
    "description": "The counter pen has not written for as long as anyone can remember. You're next in line, and you have a form.",
    "options": [
        {
            "label": "Make it work",
            "description": "Scribble, breathe on it, scribble.",
            "critical_success": "Ink flows. The whole queue gasps, and the postmistress names you Keeper of the Pen, with a small payment.",
            "success": "A thin blue line appears. You finish your form like a champion.",
            "mild_success": "It writes every other letter. You're now 'Mr o Mrs'.",
            "mild_failure": "You tear straight through the form.",
            "failure": "The chain snaps and the pen flies into the birthday cards.",
            "critical_failure": "The pen explodes over your best clothes and the postmistress's cardigan, and you replace the cardigan.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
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
                    "success": "For the person who helped save the place, the pen gives up a thin blue line at once.",
                    "failure": "The chain snaps. The postmistress says that after all you've done for them, you may keep running after it.",
                },
            ],
        },
        {
            "label": "Bring out your own pen",
            "description": "You came prepared. You always do.",
            "critical_success": "People love your pen so much that the queue pays you to borrow it, one signature at a time.",
            "success": "Smooth, swift, done. People watch you with envy.",
            "mild_success": "You lend it round and get it back chewed.",
            "mild_failure": "You lend it and never see it again.",
            "failure": "It leaks in your pocket.",
            "critical_failure": "The pen on the chain takes this badly and trips you with its chain.",
            "difficulty": "easy",
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Teach the queue your signature",
            "description": "While you're waiting.",
            "critical_success": "Your signature is so splendid that the queue forms a little class, and you go home a celebrity.",
            "success": "There's warm applause for the big loop.",
            "mild_success": "One person copies it, badly.",
            "mild_failure": "You're asked to move along, halfway through a loop.",
            "failure": "Your flourish knocks over the display of padded envelopes.",
            "critical_failure": "Someone learns it too well and starts ordering things in your name.",
            "conditions": {
                "personality": {
                    "outgoing": {
                        "min": 1,
                    },
                },
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
    ],
}
