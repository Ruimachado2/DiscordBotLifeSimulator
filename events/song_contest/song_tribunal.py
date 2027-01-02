# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   song_green_room [song_contest/song_green_room.py]: swap_the_running_order on a loss (next day)
# Always books:
#   song_performance [song_contest/song_performance.py]: any option (next day)
# --- End of story links ---

# Song contest, only after being caught with the running order: talk your
# way back on. Either way they let you sing: losing costs standing with
# the council. Leads to song_performance.

EVENT = {
    "id": "song_tribunal",
    "title": "The Chairman Would Like a Word",
    "description": "The chairman of the Little Bracing Song Contest is a small man in a very large chain. He has your fingerprints on one side of his desk and a fish and chip menu on the other.\n\n'In forty years,' he says, 'nobody has ever cheated. We rather assumed nobody wanted to win.'",
    "followup_only": True,
    "faction": "council",
    "after": {
        "event": "song_green_room",
        "option": "swap_the_running_order",
        "outcome": "loss",
    },
    "options": [
        {
            "label": "Own up",
            "description": "You wanted to sing after somebody worse.",
            "conduct": "honest",
            "critical_success": "He weeps with relief that somebody cares. You're back on, with the good microphone.",
            "success": "He confesses that he once hummed along to a rival. You part as equals, and you're back on.",
            "mild_success": "He nods for a long time. You may sing, and you may not touch any paper.",
            "mild_failure": "He accepts the apology and keeps your cough sweets as evidence. You may sing.",
            "failure": "He says he isn't cross, and writes 'cross' on a form. You may sing.",
            "critical_failure": "You own up to this, and once you've started, to several things he hadn't asked about. He lets you sing so that he can stop listening.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Blame the wind machine",
            "description": "It moves things. It's the wind.",
            "conduct": "shifty",
            "critical_success": "The wind returns the running order through the window, in your version. He bows to it. You're back on.",
            "success": "The wind picks that moment to take his hat. Case closed, and you're back on.",
            "mild_success": "He opens the window. Every paper on the desk leaves. 'Well,' he says. You're back on.",
            "mild_failure": "He'd like to believe you, and doesn't. You may sing, last, as before.",
            "failure": "He licks a finger, holds it up and looks at you. You may sing. There'll be a footnote.",
            "critical_failure": "At that moment the wind drops completely, for the first time in the history of Little Bracing. You may sing. He'll be watching.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Offer to do the washing-up",
            "description": "There's a lot of glitter in those mugs.",
            "critical_success": "You find last year's trophy at the bottom of the sink. He says it's worth ten running orders. You're back on.",
            "success": "He's never seen a draining board like it. You're back on, with a biscuit.",
            "mild_success": "Justice is done, and most of the mugs are clean. You're back on.",
            "mild_failure": "You miss a mug. He finds it. You may sing, with a sigh.",
            "failure": "Forty-one mugs later your fingers are too wrinkled to hold a microphone. You may sing without one.",
            "critical_failure": "You drop the contest's one good teapot. It came second in 1974. You may sing, if you must.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "stress": "-S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
