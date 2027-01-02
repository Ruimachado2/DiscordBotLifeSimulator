# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   season_school_mystery_newcomer [seasonal/school_mystery_newcomer.py]: ask_them_straight_out on a win (in 3 to 8 days)
# --- End of story links ---

# The newcomer in sunglasses wants a conker match.

EVENT = {
    "id": "season_conker_match",
    "title": "Conkers at Dawn",
    "once": True,
    "after": {
        "event": "season_school_mystery_newcomer",
        "option": "ask_them_straight_out",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "description": "A note, folded very small: 'BEHIND THE BIKE SHEDS. BRING A STRING.' It's the newcomer, the one in sunglasses, who you asked straight out who they were. Nobody else has ever asked. They are holding a conker so old and hard it has a name.",
    "options": [
        {
            "label": "Play fair",
            "description": "Your best conker against Reginald.",
            "critical_success": "Your conker splits Reginald clean in two. They take off the sunglasses, weep, and hand you the string. A crowd you hadn't noticed bows.",
            "success": "A long, noble match. You take it on the last swing.",
            "mild_success": "A draw. You shake hands very seriously.",
            "mild_failure": "Your conker chips. You fight on with half.",
            "failure": "Reginald goes through yours like a spoon through jelly.",
            "critical_failure": "Reginald misses the conker and finds your knuckles.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Bake yours in the oven first",
            "conduct": "shifty",
            "description": "Everyone does it. Nobody admits it.",
            "critical_success": "It's like swinging a cannonball. You win, undetected, and they give you the job of club treasurer and the biscuit money.",
            "success": "Victory, and a faint smell of roasting that they politely ignore.",
            "mild_success": "You win, but they sniff it for a long time.",
            "mild_failure": "It's overdone and cracks.",
            "failure": "They smell it at once and are deeply wounded.",
            "deadly": "Felled by the shrapnel of an over-baked conker",
            "critical_failure": "Your conker explodes in the oven just as you open the door to check it. It goes clean past your sunglasses. Reginald is declared the winner by default.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+XS"},
        },
        {
            "label": "Ask about Reginald instead",
            "description": "He looks like he's been through a lot.",
            "critical_success": "You get the whole story, three wars and a jam jar. They name you in their will as Reginald's guardian, and buy lunch.",
            "success": "They talk for an hour, happier than you've seen them.",
            "mild_success": "Reginald was found in 1987. That's the headline.",
            "mild_failure": "It's a very long story with no ending.",
            "failure": "They think you're just trying to waste time.",
            "critical_failure": "You touch Reginald. You do not touch Reginald.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Don't turn up",
            "description": "Dawn is very early.",
            "critical_success": "They turn out to be relieved, and you both admit to hating mornings over a late cocoa. A friendship for life.",
            "success": "You sleep well. They never mention it.",
            "mild_success": "A second note says 'COWARD', nicely.",
            "mild_failure": "They wait until nine and catch a chill.",
            "failure": "Everyone hears that you gave up without playing.",
            "critical_failure": "Reginald is pushed through your letterbox, at speed.",
            "checks": {"stress": -1},
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
