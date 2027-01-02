EVENT = {
    "id": "lintwold_hanger_woods",
    "title": "The Hanger Woods",
    "place": "lintwold",
    "description": (
        "You come to a forest of wire coat hangers, tall as trees, "
        "clinking softly in the breeze. Lost scarves hang from the "
        "branches. Somewhere deep inside, someone is humming."
    ),
    "options": [
        {
            "label": "Follow the humming",
            "description": "Whoever it is might know the way out.",
            "critical_success": "You find a hermit knitting in a clearing, with cocoa on. She's been lost here for 'ages', knows every path and remembers the world before the coats. The light, she says, comes to those who wait.",
            "success": "The humming comes from a friendly hermit who gives you hot cocoa and tells you stories about the world before the coats.",
            "mild_success": "The hummer is a kettle. The hermit who owns it gives you cocoa and half a story about the world before the coats. Lintwold is odd.",
            "mild_failure": "The humming moves every time you get close. After hours, you give up, tired and spooked.",
            "failure": "The humming comes from a nest of giant moths. They are not friendly. You run.",
            "critical_failure": "You follow the humming into a tangle of hangers and get properly stuck. It takes a whole night to wriggle free.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"health": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["escaped_lintwold"],
                        "happened": [
                            {
                                "event": "lintwold_hanger_woods",
                                "option": "follow_the_humming",
                                "outcome": "win",
                            }
                        ],
                    },
                    "critical_success": "The hermit has a mug waiting with your name on it. 'Back again,' she says. 'Nothing that's lost stays gone.' You talk for what would be hours anywhere else.",
                    "success": "The hermit recognises you and pours the cocoa without asking how you take it. She carries on the story exactly where she stopped.",
                    "failure": "You remember the way wrong. The humming comes from the moths.",
                }
            ],
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["lintwold_map"]},
                    "success": "From the top you hold up the Duchess's map and it all matches: the drift, the hanger, the grey hills. You feel strangely calm.",
                    "failure": "You let go with one hand to check the map and slide all the way down, burning your hands on the wire.",
                }
            ],
            "label": "Climb the tallest hanger",
            "description": "Have a look around from up high.",
            "critical_success": "From the top you can see all of Lintwold, and far off, a tiny light, like a wardrobe door left a little open. You'll know where to look.",
            "success": "From the top, the grey hills roll on for ever under a violet sky. It's breathtaking. You feel strangely calm.",
            "mild_success": "You get halfway up before it gets too wobbly. Still a decent view of the lint.",
            "mild_failure": "The hanger bends under your weight and slowly lowers you to the ground. Embarrassing, but safe.",
            "failure": "You slip and slide all the way down the hanger, burning your hands on the wire.",
            "critical_failure": "The hanger springs back like a catapult and flings you over the woods, over the lint hills and on to a very hard button the size of a bandstand. The socks hold a small service.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-M"},
            "deadly": "Catapulted by a coat hanger",
        },
        {
            "label": "Make camp and rest",
            "description": "Wrap up in a lost scarf and have a sit.",
            "critical_success": "You build a cosy den of lost scarves and sleep better than you have in years. You wake up feeling brand new.",
            "success": "You wrap yourself in three scarves and rest under the clinking branches. It's oddly soothing.",
            "mild_success": "You get some rest. One of the scarves is itchy, but you make do.",
            "mild_failure": "The clinking keeps you awake all night. You're grumpy by morning.",
            "failure": "A scarf you're wrapped in belongs to the Moth Duchess. Her guards wake you up very rudely.",
            "critical_failure": "You camp under a hanger that falls in the night. You wake up pinned to the ground like a coat.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"health": "-S"},
        },
    ],
}
