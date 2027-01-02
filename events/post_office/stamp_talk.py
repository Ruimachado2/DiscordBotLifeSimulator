# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_stamp_society [post_office/stamp_society.py]: show_them_your_album on a big win (in 4 to 12 days)
# --- End of story links ---

# A Talk on Perforations

EVENT = {
    "id": "post_stamp_talk",
    "title": "A Talk on Perforations",
    "description": "The Little Perforations Society were so taken with your album that they've put you down to give a talk. Above the chemist. In silence, naturally.",
    "after": {
        "event": "post_stamp_society",
        "option": "show_them_your_album",
        "outcome": "big_win",
        "in_days": [4, 12],
    },
    "once": True,
    "options": [
        {
            "label": "Mime the whole thing",
            "description": "Rules are rules.",
            "critical_success": "A silent talk so moving that the chairman lends you his best tweezers for life.",
            "success": "You mime the history of the postage stamp. Tiny applause, with fingertips.",
            "mild_success": "They follow most of it. 'Glue' needs three goes.",
            "mild_failure": "They think you're miming a bee.",
            "failure": "You mime licking a stamp and someone has to leave.",
            "critical_failure": "You knock the display case over in total silence, which is worse.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hand out written notes",
            "description": "With footnotes.",
            "critical_success": "Your notes are bound and put in the society's cupboard, next to the founder's.",
            "success": "They read along happily. One member underlines.",
            "mild_success": "They correct two dates, politely, in pencil.",
            "mild_failure": "You've printed them back to front.",
            "failure": "A member finds a mistake and can't say so. He points at it all evening.",
            "critical_failure": "The notes are about the wrong stamps, and they know all the right ones.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Send your apologies",
            "description": "On a very nice card.",
            "critical_success": "The card has such a good stamp on it that they count it as your talk.",
            "success": "They understand. The silence goes on without you.",
            "mild_success": "They move you to next spring.",
            "mild_failure": "Your card arrives after the meeting.",
            "failure": "You forgot the stamp. They had to pay for your card at the door and haven't got over it.",
            "critical_failure": "You sent it upside down. There's an inquiry.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
