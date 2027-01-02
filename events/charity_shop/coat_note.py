# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_coat_rail [charity_shop/coat_rail.py]: buy_the_coat on a win (in 2 to 4 days)
# --- End of story links ---

# The Note in the Ninth Pocket

EVENT = {
    "id": "thrift_coat_note",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "thrift_coat_rail",
        "option": "buy_the_coat",
        "outcome": "win",
        "in_days": [2, 4],
    },
    "title": "The Note in the Ninth Pocket",
    "description": "The buttoned pocket of your charity shop coat has come undone by itself. Inside is a note: 'Thursday, the bandstand (the little music stage in the park), bring the coat.' Of course, today is Thursday.",
    "options": [
        {
            "label": "Go to the bandstand",
            "description": "In the coat.",
            "critical_success": "An old gentleman weeps to see it, tells you wonderful stories and presses an envelope of notes on you for looking after it.",
            "success": "A nice old man admires the coat and gives you a toffee and very good advice.",
            "mild_success": "Someone waves from across the park and hurries off. You decide that was the meeting.",
            "mild_failure": "You wait two hours in the drizzle for nobody.",
            "failure": "A goose arrives, inspects the coat and takes a button.",
            "critical_failure": "Three strangers in the same coat arrive, and all of them think you're late.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"happiness": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Reply to the note",
            "description": "Write 'who's asking?' and button it back in.",
            "critical_success": "By evening there's an answer and a small wrapped present in the pocket. You and the coat now write to each other.",
            "success": "The note is gone by teatime. In its place is one that says 'fair enough'.",
            "mild_success": "You get a reply, but it's mostly about the weather.",
            "mild_failure": "Your note comes back with the spelling corrected.",
            "failure": "The button won't do up again and the pocket seems upset.",
            "critical_failure": "The reply is a list of your own secrets, neatly numbered.",
            "effects": {"intelligence": "+S"},
            "checks": {"intelligence": 1},
            "failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Take the coat back to the shop",
            "description": "You never agreed to meet anyone on Thursdays.",
            "critical_success": "The shop gives you a full refund and first pick of the new stock.",
            "success": "They take it back without a word, as though they were expecting it.",
            "mild_success": "They swap it for an anorak.",
            "mild_failure": "No returns. They point at the sign, which appears to be freshly painted.",
            "failure": "You leave it there. It's on your hook when you get home.",
            "critical_failure": "You leave it there. It's on your hook, with friends.",
            "effects": {"stress": "-S"},
            "checks": {"social": 1},
            "difficulty": "easy",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
