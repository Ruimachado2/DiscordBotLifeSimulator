# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_thrift_street_jigsaw [charity_shop/after_thrift_street_jigsaw.py]: put_it_at_the_bottom_of_the_pile on a win (in 2 to 8 days)
# --- End of story links ---

# The Jigsaw of Your Street

EVENT = {
    "id": "thrift_street_jigsaw",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.8,
    "title": "The Jigsaw of Your Street",
    "description": "Someone has donated a thousand-piece jigsaw. The picture on the box is your own street, today, with a tiny figure that looks a lot like you standing outside the charity shop.",
    "options": [
        {
            "label": "Buy it and finish it",
            "description": "You need to know.",
            "critical_success": "The last piece shows you holding a winning raffle ticket, and by teatime you are.",
            "success": "Complete at midnight, not one piece missing. You feel oddly accomplished.",
            "mild_success": "One piece is missing. It's the one with your face on.",
            "mild_failure": "You get angry with the sky pieces, which are most of it.",
            "failure": "Every time you look away, the figure has moved.",
            "critical_failure": "The finished picture shows you sweeping up a jigsaw. Then you drop it.",
            "effects": {"money": "-XS", "intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1, "stress": -1},
            "money_gained": {"critical_success": "+M"},
            "failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Show the neighbours",
            "description": "They're in it too.",
            "critical_success": "The whole street crowds round, finds itself in the picture and has a surprise party.",
            "success": "Everyone's charmed. The woman two doors down is thrilled with her piece of roof.",
            "mild_success": "They like it, apart from one who says his gate is wrong.",
            "mild_failure": "Somebody spots something in their own window that they'd rather not have discussed.",
            "failure": "It starts an argument about whose land is whose that will last for ever.",
            "critical_failure": "The council takes the box away because nobody had permission to map the street.",
            "effects": {"social": "+M"},
            "checks": {"social": 1},
            "standing": {"critical_failure": {"council": "-1"}},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["war_peace"]},
                    "success": "The whole street crowds round, and somebody finds a tiny Znarf on the pavement, waving. There's a party.",
                },
                {
                    "conditions": {"flags": ["war_street_won"]},
                    "success": "Everyone's charmed, especially by the one tiny saucer, leaving. Mr Pemberton asks to keep that piece.",
                },
            ],
        },
        {
            "label": "Put it at the bottom of the pile",
            "description": "Absolutely not.",
            "critical_success": "You find a jigsaw of a tropical beach underneath, and it's the most relaxing week you've had.",
            "success": "Somebody else can have that one. You're at peace.",
            "mild_success": "You put it down, but you keep glancing over.",
            "mild_failure": "The pile falls over and you have to pick up all thousand pieces.",
            "failure": "It's back on top before you reach the door.",
            "critical_failure": "It follows you home in a carrier bag that you don't remember taking.",
            "effects": {"stress": "-S"},
            "checks": {"stress": -1},
            "difficulty": "easy",
        },
    ],
}
