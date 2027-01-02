# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_cat_translator [inventions/cat_translator.py]: listen_to_his_gossip on a win (in 5 to 14 days)
# --- End of story links ---

# Lord Whiskerton wants his translated memoirs taken down.

EVENT = {
    "id": "invent_whiskerton_memoirs",
    "title": "The Memoirs of Lord Whiskerton",
    "after": {
        "event": "invent_cat_translator",
        "option": "listen_to_his_gossip",
        "outcome": "win",
        "in_days": [
            5,
            14,
        ],
    },
    "description": "Lord Whiskerton has walked to your house from three doors away and sat on your keyboard. 'You listened,' he says through the collar. 'Few do. Fetch a pen. We are writing my life story, and I intend to name the whole street.'",
    "options": [
        {
            "label": "Take down every word",
            "description": "Every last scandal.",
            "critical_failure": "Chapter four is about you. It's printed before you've read it, and everybody else has.",
            "failure": "He dictates for nine hours and then says he was only clearing his throat.",
            "mild_failure": "It's mostly naps, with one very good chapter about the milk.",
            "mild_success": "A slim, respectable volume. It sells a few copies at the post office.",
            "success": "A bestseller. Lord Whiskerton allows you fifteen per cent.",
            "critical_success": "A newspaper pays a fortune to print it in parts, and he mentions you, kindly, at the start of the book.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-S",
            },
        },
        {
            "label": "Edit out anything about the neighbours",
            "description": "Somebody has to live here.",
            "critical_failure": "He finds the cuts and reads them from your roof, with a megaphone he should not have.",
            "failure": "He says you are hiding the truth and is sick on the pages.",
            "mild_failure": "What's left is a pamphlet about fish.",
            "mild_success": "A gentle book about sunbeams. Everybody's safe.",
            "success": "A charming book that the whole street buys, relieved and grateful.",
            "critical_success": "The neighbours learn what you spared them. Casseroles arrive for a week.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {"success": {"neighbours": "+1"}, "critical_success": {"neighbours": "+2"}},
        },
        {
            "label": "Take the collar back",
            "description": "Publishing is over.",
            "critical_failure": "He waits until you're asleep and writes it in scratches on your front door.",
            "failure": "He won't give it up, and calls you something in a very posh voice.",
            "mild_failure": "You get it back with tooth marks.",
            "mild_success": "He hands it over with dignity and leaves.",
            "success": "He seems relieved, and naps on your lap for the first time.",
            "critical_success": "He leaves a signed first page as a keepsake. A collector gives you a silly amount for it.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
    "once": True,
}
