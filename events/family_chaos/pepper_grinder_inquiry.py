# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_reunion_cookoff [family_chaos/reunion_cookoff.py]: sabotage_the_competition on a win (in 4 to 10 days)
# --- End of story links ---

# Follows a sabotaged cook-off that nobody caught. Yet.

EVENT = {
    "id": "family_pepper_grinder_inquiry",
    "once": True,
    "title": "The Trophy Inquiry",
    "description": "The gravy boat trophy from the reunion sits on your shelf. Aunt Gwendolyn and Uncle Derek have made friends for one reason only: to find out who oversalted everything.\n\nThey are on your doorstep with a clipboard, a flask and Gran's pepper grinder in a sandwich bag.",
    "after": {
        "event": "family_reunion_cookoff",
        "option": "sabotage_the_competition",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "options": [
        {
            "label": "Confess and hand back the trophy",
            "conduct": "honest",
            "description": "It was never really yours.",
            "critical_success": "They are so moved by your honesty that they let you keep the trophy, and give you Derek's potato salad recipe as a punishment you come to enjoy.",
            "success": "You confess. There is some disapproval, then tea, then forgiveness.",
            "mild_success": "You confess to the salt but not the trifle. It is accepted, for now.",
            "mild_failure": "They accept the trophy and not the apology. Gwendolyn counts your condiments on the way out.",
            "failure": "Your confession goes into the family newsletter, on the front page.",
            "critical_failure": "Gran hears every word from the car. She doesn't speak to you for a week, and she has never been so loud about it.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Blame the potato salad",
            "conduct": "shifty",
            "description": "It was already a bit wet.",
            "critical_success": "Your idea that the salt 'moved out of the wet salad' is so convincing that they write to a university about it. You keep the trophy and your good name.",
            "success": "They go off to argue with each other, which is where this started. You keep the trophy.",
            "mild_success": "They half believe you. The trophy now lives with you on alternate months.",
            "mild_failure": "Derek is hurt, properly hurt, and you have to eat his salad to make it up to him.",
            "failure": "Gwendolyn produces a photo of you with the grinder. The trophy leaves with her.",
            "critical_failure": "The row restarts so fiercely that the next reunion is cancelled, and both sides say it's your doing.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
        },
        {
            "label": "Pretend you're out",
            "description": "Lie on the floor. Be very still.",
            "critical_success": "They give up and leave a casserole by mistake. It is delicious.",
            "success": "They wait twenty minutes, then go. The floor was quite comfortable.",
            "mild_success": "They leave a note reading 'we know', which could mean anything.",
            "mild_failure": "Derek looks through the letterbox. You make eye contact.",
            "failure": "They sit in your garden until dark, eating their own snacks and discussing you.",
            "critical_failure": "They have a spare key. Your mum gave it to them. The inquiry happens with you still on the floor.",
            "effects": {"stress": "-M"},
        },
    ],
}
