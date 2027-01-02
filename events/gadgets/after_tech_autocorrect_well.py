# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_autocorrect [gadgets/autocorrect.py]: let_it_send on a win (in 2 to 8 days)
# --- End of story links ---

# Follows tech_autocorrect, when "let_it_send" went well.

EVENT = {
    "id": "after_tech_autocorrect_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_autocorrect",
        "option": "let_it_send",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Honesty by Request",
    "description": "Letting your phone send 'please go' turned out fine, and people have noticed your gift for plain speaking. Now friends keep asking to **borrow your phone for their difficult messages**.",
    "options": [
        {
            "label": "Let the phone decide",
            "description": "Type politely and see what comes out.",
            "critical_success": "It sends such exactly right words that two old friends make it up and buy you lunch.",
            "success": "Honest, fair and very well received.",
            "mild_success": "It's mostly right, apart from one 'trousers'.",
            "mild_failure": "It tells someone their haircut 'happened'.",
            "failure": "It sends the whole thing to the person in question.",
            "critical_failure": "It resigns on your behalf from four group chats.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Write them yourself",
            "description": "A kind, human touch.",
            "critical_success": "Your words are so lovely that people save them for ever.",
            "success": "A thoughtful message and a grateful friend.",
            "mild_success": "It does the job.",
            "mild_failure": "You spend an hour choosing between 'hi' and 'hey'.",
            "failure": "Your friend says it doesn't sound like them at all.",
            "critical_failure": "You sign it with your own name and now it's your argument.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Guard your phone",
            "description": "No. Get your own.",
            "critical_success": "You switch it off and have a blissful evening nobody can spoil.",
            "success": "Peace and quiet.",
            "mild_success": "They sulk, briefly.",
            "mild_failure": "They borrow someone else's and tell them you're stingy.",
            "failure": "Your phone sends 'please go' to the lot of them.",
            "critical_failure": "It sends 'please go' to everyone you know, and they do.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
