# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   zombie_horde_ramble [zombie/horde_ramble.py]: join_the_ramble on high success (in 2 to 7 days)
# --- End of story links ---

# Days after the ramble: whose arm is this, anyway?

EVENT = {
    "id": "zombie_spare_arm",
    "forms": ["zombie"],
    "once": True,
    "after": {
        "event": "zombie_horde_ramble",
        "option": "join_the_ramble",
        "outcome": "success",
        "in_days": [2, 7],
    },
    "title": "About That Spare Arm",
    "description": "On the Sunday walk someone lent you a spare arm. It's been very handy. Now there's a one-armed man at the door with the horde's clipboard, moaning politely. The arm, which has grown fond of your kitchen, is hiding behind the kettle.",
    "options": [
        {
            "label": "Give it back, washed and ironed",
            "conduct": "honest",
            "description": "Return things as you'd like to find them.",
            "critical_success": "He is so touched by the ironing that he makes you Honorary Treasurer of the Sunday Walk, which involves no money at all.",
            "success": "He clicks it back on and shakes your hand with it.",
            "mild_success": "He takes it back, though it gives you a last little wave.",
            "mild_failure": "You've ironed a crease into the elbow. He bends it and sighs.",
            "failure": "The arm will not leave. You have to pull it off the fridge door.",
            "critical_failure": "The arm grabs your ear on the way out and takes it with it.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Ask to borrow it a bit longer",
            "description": "You've got shelves to put up.",
            "critical_success": "He says keep it until the shelves are up, and sends a leg round to help.",
            "success": "He agrees to one more week, for a jar of brains-shaped jelly.",
            "mild_success": "He agrees, but the arm has to be home by ten.",
            "mild_failure": "The arm puts your shelves up wrong out of loyalty to him.",
            "failure": "He takes this very badly and groans until the windows shake.",
            "critical_failure": "The whole horde arrives to put you on trial on your lawn.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Let the arm decide",
            "description": "It's a grown arm.",
            "critical_success": "The arm arranges to be shared: weekdays with him, weekends with you. Everyone's thrilled.",
            "success": "It points at him, then gives you a fond pat on the way past.",
            "mild_success": "It can't decide and does a lap of the kitchen first.",
            "mild_failure": "It points at the biscuit tin and stays where the biscuits are.",
            "failure": "It points at him, rudely, on its way to you. He is hurt.",
            "critical_failure": "It chooses the cat flap and freedom. Neither of you gets it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Pretend you only have the two",
            "conduct": "shifty",
            "description": "Count them. Go on.",
            "critical_success": "You're so convincing he counts his own, finds one too few and goes off to check the riverbank.",
            "success": "He shrugs, which takes him a while with one side, and goes.",
            "mild_success": "He leaves a note on the clipboard with your name on it.",
            "mild_failure": "The arm waves from behind the kettle.",
            "failure": "The arm tells him where you are by tapping the kettle in Morse code.",
            "critical_failure": "Your own arm drops off mid-wave. He takes that one instead.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
