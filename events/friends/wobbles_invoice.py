# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_imaginary_returns [friends/imaginary_returns.py]: pay_him_in_imaginary_money on a loss (in 3 to 9 days)
# --- End of story links ---

# Follows getting the imaginary back pay wrong.

EVENT = {
    "id": "friend_wobbles_invoice",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "Captain Wobbles Wants It in Writing",
    "after": {
        "event": "friend_imaginary_returns",
        "option": "pay_him_in_imaginary_money",
        "outcome": "loss",
        "in_days": [3, 9],
    },
    "description": "An envelope you can't see has landed on the mat with a very real thud. Captain Wobbles, still sore about the imaginary back pay, has sent a final demand: twenty-six years of tea parties, one sea battle and the night he sat up with you about the thing under the bed.",
    "options": [
        {
            "label": "Read the whole invoice",
            "description": "Line by imaginary line.",
            "critical_success": "Item forty: 'stayed until you fell asleep'. Price: nothing. You both have a cry and he tears the whole thing up.",
            "success": "Halfway down you remember the sea battle. You reminisce until late and he knocks most of it off.",
            "mild_success": "You query the sea battle. He accepts a small reduction and a biscuit.",
            "mild_failure": "It runs to ninety pages. You lose your place and have to start again, out loud.",
            "failure": "You laugh at the line about the thing under the bed. It was not funny to him then and it isn't now.",
            "critical_failure": "Reading it aloud on the bus, you get a whole deck to yourself and a leaflet about talking to someone.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Offer him a job instead",
            "description": "Imaginary deputy. Imaginary desk.",
            "critical_success": "He is made Admiral of the Spare Room and has never been happier. Your to-do list quietly starts getting done.",
            "success": "He takes the post. He reminds you about bin day, invisibly and without fail.",
            "mild_success": "He accepts on a trial basis and spends it choosing a hat.",
            "mild_failure": "He wants to know about the pension.",
            "failure": "He organises your sock drawer by rank and will not explain the ranks.",
            "critical_failure": "He calls a strike on day one and pickets the kettle.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Dispute it",
            "description": "You were seven. You signed nothing.",
            "critical_success": "You find the treasure map you both signed in crayon. Clause one says friends never charge. He is beaten, and oddly pleased.",
            "success": "You point out he ate all the pretend cake. Call it even.",
            "mild_success": "You argue to a draw and he goes for a long imaginary walk.",
            "mild_failure": "He brings out a crayon contract. It does look like your handwriting.",
            "failure": "He calls you 'no fun any more', which lands harder than expected.",
            "critical_failure": "You shout at the empty doorway just as the postman arrives.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
