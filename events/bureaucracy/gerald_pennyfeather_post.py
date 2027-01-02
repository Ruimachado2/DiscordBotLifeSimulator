# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_deed_poll_mix_up [bureaucracy/deed_poll_mix_up.py]: embrace_being_gerald on a win (in 5 to 14 days)
# --- End of story links ---

# Follows embracing the deed poll mistake: being Gerald has responsibilities.

EVENT = {
    "id": "admin_gerald_pennyfeather_post",
    "title": "Gerald Is Expected",
    "description": "A heavy cream envelope arrives for Gerald Pennyfeather the Third. That's you now, remember. It's from the Pennyfeather Family Society. Gerald the Second has died at a great age, peacefully and in the middle of complaining, and the family would like to meet the new Gerald.",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "admin_deed_poll_mix_up",
        "option": "embrace_being_gerald",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "options": [
        {
            "label": "Go, and be magnificently Gerald",
            "description": "Borrow a waistcoat.",
            "critical_success": "Your Gerald is so convincing that an aunt says you have 'the Pennyfeather chin'. You come home with family money and a silver-topped cane.",
            "success": "The family take to you at once. There's a modest inheritance and an enormous trifle.",
            "mild_success": "You get through the afternoon and are left a small sum and a large barometer.",
            "mild_failure": "You're asked about childhood summers at Pennyfeather Hall and invent a moat. There was no moat.",
            "failure": "A cousin produces a photograph of the real Gerald the Third. He is six foot seven. You're not.",
            "critical_failure": "You're unmasked over the soup and made to pay for the soup, the waistcoat and the cousin's train fare.",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Tell them the clerk made a mistake",
            "conduct": "honest",
            "description": "Honesty, at this late stage.",
            "critical_success": "They're so charmed by the truth that they adopt you into the family anyway. You're the first Pennyfeather by typing error.",
            "success": "They laugh, give you a slice of cake and ask you to stay Gerald at Christmas.",
            "mild_success": "They accept it, stiffly, and you're allowed to finish your tea.",
            "mild_failure": "They think it's Gerald's usual nonsense and won't believe a word.",
            "failure": "A great-uncle calls you an impostor and hits the table with his hearing horn.",
            "critical_failure": "The Society sends the bill for eight years of Gerald's unpaid membership, on the grounds that somebody has to.",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send your regrets",
            "description": "Gerald cannot come.",
            "critical_success": "Your regrets are so beautifully worded that they post you Gerald the Second's pocket watch for your manners.",
            "success": "They reply with a black-edged card and no further questions.",
            "mild_success": "They send a second invitation, and a third, but they tire before you do.",
            "mild_failure": "They decide to come to you instead, and eat everything in the house.",
            "failure": "The Society strikes you off the family tree with a ruler, which somehow hurts.",
            "critical_failure": "They report Gerald missing. It takes a week to persuade a constable that you're found.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS", "happiness": "-S"},
        },
        {
            "label": "Change your name back, quickly",
            "description": "Before there are more relatives.",
            "critical_success": "The same clerk, mortified, fixes it for free and throws in a voucher. You are gloriously yourself again.",
            "success": "Three forms and a stamp, and Gerald is no more. You feel oddly sad and very relieved.",
            "mild_success": "You're yourself again everywhere but the dentist, who likes Gerald better.",
            "mild_failure": "The clerk types 'Gerald the Fourth'.",
            "failure": "The form needs Gerald's signature and yours, and they must not look alike.",
            "critical_failure": "You're registered as both, and sent two tax bills.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
