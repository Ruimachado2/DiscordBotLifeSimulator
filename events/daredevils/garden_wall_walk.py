# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_garden_wall_walk [daredevils/after_dare_garden_wall_walk.py]: take_it_slowly_one_wall_at_a_time on a win (in 2 to 8 days)
# --- End of story links ---

# Walking the whole length of the street on the garden walls.

EVENT = {
    "id": "dare_garden_wall_walk",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Wall Walk",
    "description": (
        "Someone has noticed that every garden wall on your street is almost the same height. "
        "A challenge has been issued: walk the whole row without touching the ground. There are "
        "eleven walls, two gates, one very small gap and a hedge that has views.\n\n"
        "A woman at number nine is already filming from her window."
    ),
    "options": [
        {
            "label": "Walk it with arms out",
            "description": "Confidence is half of balance.",
            "critical_success": "You glide along like a gymnast, hop the gap and bow at the end. The woman at number nine posts it online and it does very well.",
            "success": "A steady walk, a clean jump at the gap and a round of applause from the pavement.",
            "mild_success": "You wobble twice and swear once but you reach the end. The hedge got a few leaves of you.",
            "mild_failure": "You step into the hedge at wall seven and are there for a while.",
            "failure": "You slip at the gate and land in a rose bush, which has opinions.",
            "critical_failure": "You fall off the wall into a pond. The pond was not on the map and now it has a fish in your shoe.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -20},
            "text_variants": [
                {
                    "conditions": {"flags": ["spider_powers"]},
                    "success": "Your feet stick to the brickwork. You stroll all eleven walls, step round the gap sideways and pretend it was balance.",
                    "mild_success": "You only stick twice. The second time you have to leave a sock behind.",
                    "failure": "Halfway across the gap your stickiness picks its moment to stop. You land in a rose bush, which has opinions.",
                },
            ],
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Take it slowly, one wall at a time",
            "description": "No heroics. Just walls.",
            "critical_success": "Slow and steady wins. You finish, someone brings you tea, and a retired judge gives you a score of nine.",
            "success": "You inch along with great dignity and reach the end without a scratch.",
            "mild_success": "It takes forty minutes but you do it, and a cat joins you for the last part.",
            "mild_failure": "You stop at wall four to think and get stuck there until a neighbour fetches a stool.",
            "failure": "A dog barks and you drop to the ground. You walk the rest of the street like a normal person.",
            "critical_failure": "The wall at number six is a lot looser than it looks. It comes with you.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Run it",
            "description": "Momentum is a friend.",
            "critical_success": "You fly the whole row in under a minute, and a man with a stopwatch asks if you'd like to enter something.",
            "success": "You sprint it, barely touching anything. The pavement cheers and a gate swings shut behind you.",
            "mild_success": "You make nine walls before you jump down, panting and pleased.",
            "mild_failure": "You trip over a gnome at wall five. The gnome is fine.",
            "failure": "You miss the gap and land on someone's bin, which collapses beneath you.",
            "critical_failure": "You run straight off the last wall into the path of a delivery van that was not parking at all. The parcel was for you, which everyone agrees is the worst part.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -20},
            "deadly": "Ran out of garden wall",
        },
        {
            "label": "Hold the stopwatch instead",
            "description": "Be the official timekeeper.",
            "critical_success": "You time it so well the winner buys you a pie, and the next challenger gives you a tip.",
            "success": "You get the times right, shout encouragement and leave with a free biscuit.",
            "mild_success": "Your timing is fine but you also drop the stopwatch into the hedge.",
            "mild_failure": "The contestants argue over your times and everyone glares at you.",
            "failure": "You forget to press start. Nobody is pleased and a small fight breaks out.",
            "critical_failure": "You press start at the wrong end and the winner is declared by a goose.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
    ],
}
