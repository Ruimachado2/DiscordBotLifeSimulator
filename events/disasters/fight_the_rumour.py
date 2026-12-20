# Dealing with a spreading rumour (data/disasters.py).

EVENT = {
    "id": "disaster_fight_the_rumour",
    "title": "Everyone's Talking About the Goat",
    "description": (
        "The rumour is still going. People nudge each other when you walk past. "
        "Somebody has made a sign for the newsagent's window: 'GOAT IN THE ATTIC?? "
        "ASK {name}'. A child asked you for goat milk this morning.\n\n"
        "Every day you leave it, more people hear it."
    ),
    "conditions": {"flags": ["disaster_rumour"]},
    "no_tokens": True,
    "options": [
        {
            "label": "Hold an open house",
            "description": "Show everyone the attic. No goat. Case closed.",
            "critical_success": "Half the town comes. No goat. Free sandwiches. You become very popular. The rumour is dead.",
            "success": "People tramp through the attic, see no goat, and go home. The rumour is dead.",
            "mild_success": "A few come, see nothing, and tell the others. It fades. The rumour is dead.",
            "mild_failure": "Someone finds a bag of hay in the attic. Where did that come from? The rumour spreads.",
            "failure": "A goat walks in through the front door while everyone is watching. It isn't yours. Nobody believes that.",
            "critical_failure": "Three goats walk in. Everyone screams. The rumour goes national.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "money": "-S"},
            "failure_effects": {"social": "-M"},
            "sets": {"flags": ["-disaster_rumour"], "rep": {"neighbours": "+1"}},
            "failure_sets": {"flags": ["spread_rumour"]},
        },
        {
            "label": "Lean into it",
            "description": "Get a goat. Become the goat person. Own it.",
            "critical_success": "You get a goat, call her Margaret, and become the town's favourite eccentric. Nobody calls it a rumour any more: it's just true, and wonderful.",
            "success": "You buy a goat. People stop whispering because there's nothing left to whisper. It's over, and the goat stays.",
            "mild_success": "The goat eats your curtains, but the rumour has nowhere left to go. It's over.",
            "mild_failure": "Now people say you've got two goats. The rumour grows.",
            "failure": "The goat escapes and eats the mayor's hat. The rumour becomes a legend.",
            "critical_failure": "The goat gets onto the roof and won't come down. The news helicopter arrives.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "sets": {"flags": ["-disaster_rumour"], "pets": "+1"},
            "failure_sets": {"flags": ["spread_rumour"]},
        },
        {
            "label": "Find out who started it",
            "description": "Follow the gossip back to its source.",
            "critical_success": "You trace it to your nosy neighbour's budgie, which learned to say 'goat' from the telly. Everyone laughs. It's over.",
            "success": "You find who started it and they own up in public. The rumour is dead.",
            "mild_success": "You find the culprit. They apologise, quietly. It fades out.",
            "mild_failure": "Every person you ask says they heard it from you.",
            "failure": "You end up starting a new rumour: that you're investigating a goat. It spreads.",
            "critical_failure": "You find out it was you. You said it in your sleep on the bus. It spreads even faster.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_rumour"]},
            "failure_sets": {"flags": ["spread_rumour"]},
        },
    ],
}
