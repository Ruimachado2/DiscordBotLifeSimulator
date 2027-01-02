# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_clone_machine [inventions/clone_machine.py]: fight_the_clone_for_your_identity on a win (in 10 to 25 days)
# May book:
#   invent_clone_choir [inventions/clone_choir.py]: visit_your_better_self on a win (in 8 to 20 days)
# --- End of story links ---

# The defeated clone is doing irritatingly well in Wales.

EVENT = {
    "id": "invent_clone_postcard",
    "title": "Greetings From Wales",
    "stages": [
        "young_adult",
        "adult",
    ],
    "after": {
        "event": "invent_clone_machine",
        "option": "fight_the_clone_for_your_identity",
        "outcome": "win",
        "in_days": [
            10,
            25,
        ],
    },
    "description": "A postcard of a castle arrives in your own handwriting, but neater. Your clone, the one you saw off in the hallway, is in Wales now. It has a bakery, a choir and a firm handshake that's locally famous. It would like you to visit. It has made up the spare bed, obviously.",
    "options": [
        {
            "label": "Visit your better self",
            "description": "Make peace.",
            "critical_failure": "Everyone in the village thinks you're the clone having a bad week. You're marched to choir.",
            "failure": "It's better than you at everything for three solid days.",
            "mild_failure": "You spend the visit being compared, out loud, by a baker.",
            "mild_success": "A civil weekend. You come home with a loaf.",
            "success": "You get on very well, which makes sense. You come home calm and well fed.",
            "critical_success": "It teaches you the handshake and signs over half the bakery's takings, 'being family'.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "health": "+S",
            },
            "failure_effects": {
                "stress": 15,
                "happiness": "-S",
            },
        },
        {
            "label": "Send a short, cold reply",
            "key": "send_a_curt_reply",
            "description": "You won that fight.",
            "critical_failure": "It replies with a warm, forgiving, twelve-page letter. You can't bear it.",
            "failure": "It takes your cold reply beautifully, which is worse.",
            "mild_failure": "You make a spelling mistake and it sends your note back, corrected.",
            "mild_success": "You write 'No thank you.' That seems to settle it.",
            "success": "You feel clean, clear and entirely yourself.",
            "critical_success": "It respects you so much that it sends a Christmas cheque every year. It's early.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
                "money": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Get it to do your tax by post",
            "description": "It owes you for the hallway.",
            "critical_failure": "It does your tax honestly. That is the problem.",
            "failure": "It returns the forms with a loving note about how messy your papers are.",
            "mild_failure": "It does half and asks you to think about your life.",
            "mild_success": "Done, neatly, with a doodle of a sheep.",
            "success": "It finds that the tax office owes you money. Of course it does.",
            "critical_success": "It gets you so much money back that you almost feel bad about the fight in the hallway. Almost.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
    "once": True,
}
