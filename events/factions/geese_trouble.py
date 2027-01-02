# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_geese_trouble [factions/after_faction_geese_trouble.py]: go_about_in_a_false_moustache on a win (in 2 to 8 days)
# --- End of story links ---

# Trouble: the geese hate the character.

EVENT = {
    "id": "faction_geese_trouble",
    "title": "The Geese Have Passed a Motion",
    "description": "There's a goose on every wall you pass. None of them honks. A notice has been pinned up by the pond: your name, a drawing of your face and the words 'NOT TO BE SERVED, GREETED OR LET BY'.\n\nThe geese have had enough of you.",
    "faction": "geese",
    "conditions": {"rep": {"geese": {"max": -4}}},
    "weight": 2,
    "options": [
        {
            "label": "Apologise before the Assembly",
            "description": "All forty pages of it.",
            "critical_success": "Your apology is so fine that they weep, tear down the notice and give you a commemorative crust.",
            "success": "They hear you out and vote to let you off. The notice comes down.",
            "mild_success": "They accept it 'for now', and cross out one of the three things.",
            "mild_failure": "You use the wrong form of address and have to start again. They're unmoved.",
            "failure": "You're told to come back with a better one.",
            "critical_failure": "You mention Christmas. Nobody knows why you did. The notice gets bigger.",
            "checks": {"social": 1, "intelligence": 1},
            "sets": {"rep": {"geese": "+4"}},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Send a cartload of good bread",
            "description": "To say sorry properly.",
            "critical_success": "The finest loaves they've ever seen. All is forgiven, and you're sent a goose's thank-you card.",
            "success": "They inspect the bread, approve it and call off the glaring.",
            "mild_success": "They take the bread and stay unfriendly.",
            "mild_failure": "One loaf is a day old. It's all they talk about.",
            "failure": "They eat it and deny ever receiving it.",
            "critical_failure": "The cart tips into the pond in front of everyone. They think you did it on purpose.",
            "effects": {"money": "-M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"geese": "+3"}},
        },
        {
            "label": "Tear down the notice",
            "description": "You will not be bullied by waterfowl.",
            "critical_success": "You tear it down with such style that they're too impressed to carry on. They agree to stop, though they don't like it.",
            "success": "It comes down and stays down, and you feel proud.",
            "mild_success": "You get it down. Another goes up by teatime.",
            "mild_failure": "A goose takes your sleeve while you're reaching.",
            "failure": "They put up twelve more and follow you about with them.",
            "critical_failure": "Forty geese answer one honk, and then forty more. The notice is pinned back up where you were standing.",
            "deadly": "Tore down a goose notice within earshot of forty geese",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -25, "stress": 20},
        },
        {
            "label": "Go about in a false moustache",
            "description": "Who, me?",
            "critical_success": "Nobody suspects a thing, and you overhear that the motion expires soon.",
            "success": "You pass unnoticed and get your errands done.",
            "mild_success": "You get by, itching.",
            "mild_failure": "A goose looks twice.",
            "failure": "The moustache falls off outside the pond.",
            "critical_failure": "You've disguised yourself, by sheer bad luck, as the only other person on a goose notice.",
            "conduct": "shifty",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
