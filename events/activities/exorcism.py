# Getting rid of a ghost (an activity: players pick it with /activity).
# The way out of being haunted (events/bureaucracy/legally_dead.py).

EVENT = {
    "id": "activity_exorcism",
    # An activity: never the day's event, its options are picked with /activity.
    "activity": True,
    "title": "Get Out of My House",
    "description": (
        "The ghost from the Department of Records is still with you. It "
        "moves your shoes, sighs down the back of your neck and has started "
        "leaving notes on the bathroom mirror, all of them about 'patches'.\n\n"
        "Enough is enough. It's time for an exorcism."
    ),
    "conditions": {"flags": ["haunted"]},
    "options": [
        {
            "label": "Hire a professional exorcist",
            "description": "She has a van, a flask and very good reviews.",
            "critical_success": (
                "The exorcist takes one look, says one word and the ghost leaves so fast it forgets its hat. She gives you money off because it was so easy."
            ),
            "success": (
                "Candles, chanting and a serious telling-off. The ghost packs up and goes. The house feels warm for the first time in ages."
            ),
            "mild_success": (
                "The ghost goes, in the end, after the exorcist agrees to write it a job reference."
            ),
            "mild_failure": (
                "The exorcist gets the ghost as far as the front step, then her working day ends. It wanders back in. You don't get your money back."
            ),
            "failure": (
                "The exorcist and the ghost turn out to be old friends. They "
                "drink your tea, talk until midnight and only one of them "
                "leaves."
            ),
            "critical_failure": (
                "The exorcist runs out screaming. The ghost keeps her flask "
                "and her van keys, and now it's smug as well."
            ),
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-M", "stress": "-M", "happiness": "+M"},
            "sets": {"flags": ["-haunted"]},
        },
        {
            "label": "Exorcise it with table salt",
            "description": "You watched a video. Most of it.",
            "critical_success": (
                "Your salt circle is so perfect that the ghost applauds, "
                "admits defeat and steps out of your life through the cat "
                "flap."
            ),
            "success": (
                "You read the chant off your phone in your best deep voice. "
                "The ghost cringes so hard that it leaves."
            ),
            "mild_success": (
                "The ghost goes, mainly to get away from the salt in the carpet. You'll be vacuuming for weeks."
            ),
            "mild_failure": (
                "Your circle has a gap in it. The ghost steps through, looks at you and tuts."
            ),
            "failure": (
                "You trap yourself inside the salt circle instead, somehow. The ghost watches you try to work it out."
            ),
            "critical_failure": (
                "You use sugar. The ghost loves sugar. It is now stronger, "
                "stickier and going nowhere."
            ),
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"flags": ["-haunted"]},
        },
        {
            "label": "Haunt the ghost back",
            "key": "out_haunt_the_ghost",
            "description": "Two can play at rattling chains.",
            "critical_success": (
                "You haunt the ghost so well that it asks you to stop, says the house is yours and moves to the seaside."
            ),
            "success": (
                "After a week of 3am moaning from under a bedsheet, the ghost can't bear it any more and leaves."
            ),
            "mild_success": (
                "The ghost leaves, but only because you've both lost your "
                "voices and it gave up first."
            ),
            "mild_failure": ("The ghost gives your moaning four out of ten and offers some notes."),
            "failure": (
                "You walk into a door in your bedsheet. The ghost hasn't "
                "laughed this much since 1911, so it's staying."
            ),
            "critical_failure": (
                "You're so convincing that a second exorcist is called, on "
                "you. The ghost holds the door open for them."
            ),
            "checks": {"happiness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "sets": {"flags": ["-haunted"]},
        },
        {
            "label": "Ask the ghost to leave",
            "description": "A cup of tea and an honest chat.",
            "critical_success": (
                "It turns out nobody has ever said please. The ghost weeps, "
                "tidies the kitchen and goes."
            ),
            "success": (
                "You agree that the house belongs to the ghost. Happy to win, it shakes your hand with its cold one and leaves."
            ),
            "mild_success": (
                "The ghost agrees to go if you keep its chair free. You keep the chair. It goes."
            ),
            "mild_failure": (
                "The ghost says it'll think about it. It thinks about it on your bed."
            ),
            "failure": ("The ghost takes the tea as an invitation to move in properly."),
            "critical_failure": (
                "You say 'make yourself at home' by accident. To a ghost. A ghost has to do what you say."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "stress": "-S"},
            "sets": {"flags": ["-haunted"]},
        },
    ],
}
